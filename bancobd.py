import sqlite3
import re
from pathlib import Path
from decimal import Decimal


class BaseDatos:
    """Administra la base de datos del sistema bancario."""

    def __init__(self):
        self.ruta = Path(__file__).resolve().parent / "banco.db"
        self.inicializar()

    def conectar(self):
        conexion = sqlite3.connect(self.ruta)
        conexion.execute("PRAGMA foreign_keys = ON")
        return conexion

    def inicializar(self):
        conexion = self.conectar()

        try:
            with conexion:
                conexion.execute("""
                    CREATE TABLE IF NOT EXISTS cuentas (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        numero_cuenta TEXT UNIQUE NOT NULL,
                        titular TEXT NOT NULL,
                        saldo INTEGER NOT NULL DEFAULT 0
                            CHECK (saldo >= 0)
                    )
                """)

                conexion.execute("""
                    CREATE TABLE IF NOT EXISTS movimientos (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        cuenta_id INTEGER NOT NULL,
                        tipo TEXT NOT NULL
                            CHECK (tipo IN ('Deposito', 'Retiro')),
                        importe INTEGER NOT NULL
                            CHECK (importe > 0),
                        saldo_resultante INTEGER NOT NULL,
                        fecha TEXT NOT NULL DEFAULT
                            (datetime('now', 'localtime')),
                        FOREIGN KEY (cuenta_id)
                            REFERENCES cuentas(id)
                    )
                """)

            print("PASS: Base de datos inicializada correctamente.")
            print("PASS: Tabla de cuentas disponible.")
            print("PASS: Tabla de movimientos disponible.")

        finally:
            conexion.close()


class Banco:
    """Administra las operaciones del sistema bancario."""

    def __init__(self, base_datos):
        self.bd = base_datos

    def abrir_cuenta(self, titular):
        titular = " ".join(titular.split())

        if len(titular.split()) < 2:
            raise ValueError(
                "Ingresa el nombre completo del titular."
            )

        if not all(c.isalpha() or c.isspace() for c in titular):
            raise ValueError(
                "El nombre solo debe contener letras."
            )

        conexion = self.bd.conectar()

        try:
            with conexion:
                conexion.execute("BEGIN IMMEDIATE")

                cursor = conexion.execute("""
                    SELECT COALESCE(MAX(id), 0) + 1
                    FROM cuentas
                """)

                siguiente = cursor.fetchone()[0]
                numero = f"{siguiente:04d}"

                conexion.execute("""
                    INSERT INTO cuentas
                    (numero_cuenta, titular, saldo)
                    VALUES (?, ?, ?)
                """, (numero, titular, 0))

            return numero

        finally:
            conexion.close()

    def buscar_cuenta(self, numero):
        conexion = self.bd.conectar()
        conexion.row_factory = sqlite3.Row

        try:
            cuenta = conexion.execute("""
                SELECT * FROM cuentas
                WHERE numero_cuenta = ?
            """, (numero.strip(),)).fetchone()

            if cuenta is None:
                raise ValueError("La cuenta no existe.")

            return dict(cuenta)

        finally:
            conexion.close()

    def validar_importe(self, importe):
        texto = str(importe).strip()

        if not re.fullmatch(r"[0-9]+(\.[0-9]{1,2})?", texto):
            raise ValueError(
                "Ingresa un importe válido con hasta dos decimales."
            )

        if Decimal(texto) > Decimal("92233720368547758.07"):
            raise ValueError(
                "El importe supera el límite permitido."
            )

        centavos = int(Decimal(texto) * 100)

        if centavos <= 0:
            raise ValueError(
                "El importe debe ser mayor a cero."
            )

        return centavos

    def depositar(self, numero, importe):
        return self.realizar_operacion(
            numero, importe, "Deposito"
        )

    def retirar(self, numero, importe):
        return self.realizar_operacion(
            numero, importe, "Retiro"
        )

    def realizar_operacion(self, numero, importe, tipo):
        centavos = self.validar_importe(importe)

        if tipo not in ("Deposito", "Retiro"):
            raise ValueError("Operación no válida.")

        conexion = self.bd.conectar()

        try:
            with conexion:
                conexion.execute("BEGIN IMMEDIATE")

                cuenta = conexion.execute("""
                    SELECT id, saldo
                    FROM cuentas
                    WHERE numero_cuenta = ?
                """, (numero.strip(),)).fetchone()

                if cuenta is None:
                    raise ValueError("La cuenta no existe.")

                cuenta_id, saldo_actual = cuenta

                if tipo == "Deposito":
                    nuevo_saldo = saldo_actual + centavos

                else:
                    if centavos > saldo_actual:
                        raise ValueError("Saldo insuficiente.")

                    nuevo_saldo = saldo_actual - centavos

                if nuevo_saldo > 9223372036854775807:
                    raise ValueError(
                        "Se supera el saldo máximo."
                    )

                conexion.execute("""
                    UPDATE cuentas
                    SET saldo = ?
                    WHERE id = ?
                """, (nuevo_saldo, cuenta_id))

                conexion.execute("""
                    INSERT INTO movimientos
                    (cuenta_id, tipo, importe, saldo_resultante)
                    VALUES (?, ?, ?, ?)
                """, (
                    cuenta_id,
                    tipo,
                    centavos,
                    nuevo_saldo
                ))

            return nuevo_saldo

        finally:
            conexion.close()

    def consultar_historial(self, numero):
        cuenta = self.buscar_cuenta(numero)

        conexion = self.bd.conectar()
        conexion.row_factory = sqlite3.Row

        try:
            movimientos = conexion.execute("""
                SELECT fecha, tipo, importe, saldo_resultante
                FROM movimientos
                WHERE cuenta_id = ?
                ORDER BY id DESC
            """, (cuenta["id"],)).fetchall()

            return [
                dict(movimiento)
                for movimiento in movimientos
            ]

        finally:
            conexion.close()


if __name__ == "__main__":
    base_datos = BaseDatos()
    banco = Banco(base_datos)

    print("\n=== PRUEBAS DE OPERACIONES BANCARIAS ===")

    numero = banco.abrir_cuenta("Carlos Ramirez")
    print(f"Cuenta de prueba: {numero}")

    assert banco.buscar_cuenta(numero)["saldo"] == 0
    print("PASS: Saldo inicial de $0.00")

    saldo = banco.depositar(numero, "1000.00")
    assert saldo == 100000
    print("PASS: Deposito de $1000.00")

    saldo = banco.retirar(numero, "350.00")
    assert saldo == 65000
    print("PASS: Retiro de $350.00")
    print("PASS: Saldo actual de $650.00")

    historial_anterior = banco.consultar_historial(numero)

    try:
        banco.retirar(numero, "700.00")

    except ValueError as error:
        print(f"PASS: Retiro rechazado. {error}")

    else:
        raise AssertionError(
            "Se acepto un retiro sin fondos."
        )

    for importe in ["-100", "0", "abc", "10.999"]:
        try:
            banco.depositar(numero, importe)

        except ValueError:
            print(
                f"PASS: Importe invalido rechazado: {importe}"
            )

        else:
            raise AssertionError(
                "Se acepto un importe invalido."
            )

    assert banco.buscar_cuenta(numero)["saldo"] == 65000
    print("PASS: Saldo intacto despues de los rechazos.")

    assert banco.consultar_historial(numero) == historial_anterior
    assert len(historial_anterior) == 2
    print("PASS: Historial intacto despues de los rechazos.")

    banco = Banco(BaseDatos())

    assert banco.buscar_cuenta(numero)["saldo"] == 65000
    assert banco.consultar_historial(numero) == historial_anterior
    print("PASS: Persistencia de saldo e historial.")

    saldo = banco.retirar(numero, "650.00")
    assert saldo == 0
    print("PASS: Retiro exacto del saldo disponible.")
    print("PASS: Saldo final de $0.00")

    assert len(banco.consultar_historial(numero)) == 3
    print("PASS: Historial final correcto.")

    print("\n=== TODAS LAS PRUEBAS SUPERADAS ===")
