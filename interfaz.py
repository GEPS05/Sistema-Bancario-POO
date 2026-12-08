
import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from decimal import Decimal

from bancobd import BaseDatos, Banco


class InterfazBanco:
    """Administra la interfaz gráfica del sistema bancario."""

    def __init__(self, ventana):
        self.ventana = ventana
        self.banco = Banco(BaseDatos())
        self.cuenta_actual = None

        # Paleta de colores
        self.fondo = "#0F172A"
        self.panel = "#1E293B"
        self.blanco = "#F8FAFC"
        self.gris = "#94A3B8"
        self.azul = "#2563EB"
        self.verde = "#059669"
        self.naranja = "#B45309"
        self.entrada_color = "#334155"

        self.ventana.title("Sistema Bancario | v1.0")
        self.ventana.configure(bg=self.fondo)

        ancho = min(1100, ventana.winfo_screenwidth() - 80)
        alto = min(760, ventana.winfo_screenheight() - 100)

        x = (ventana.winfo_screenwidth() - ancho) // 2
        y = (ventana.winfo_screenheight() - alto) // 2

        self.ventana.geometry(f"{ancho}x{alto}+{x}+{y}")
        self.ventana.minsize(760, 580)

        self.crear_estilos()
        self.crear_interfaz()

    def crear_estilos(self):
        estilo = ttk.Style()
        estilo.theme_use("clam")

        estilo.configure(
            "Treeview",
            background=self.panel,
            foreground=self.blanco,
            fieldbackground=self.panel,
            borderwidth=0,
            rowheight=29,
            font=("Segoe UI", 10)
        )

        estilo.configure(
            "Treeview.Heading",
            background="#334155",
            foreground=self.blanco,
            relief="flat",
            font=("Segoe UI", 10, "bold")
        )

        estilo.map(
            "Treeview",
            background=[("selected", self.azul)],
            foreground=[("selected", self.blanco)]
        )

        estilo.configure(
            "Vertical.TScrollbar",
            background="#475569",
            troughcolor=self.panel,
            bordercolor=self.panel,
            arrowcolor=self.blanco
        )

    def etiqueta(self, padre, texto, tamano=11,
                 color=None, negrita=False):

        return tk.Label(
            padre,
            text=texto,
            bg=padre.cget("bg"),
            fg=color or self.blanco,
            font=(
                "Segoe UI",
                tamano,
                "bold" if negrita else "normal"
            )
        )

    def entrada(self, padre, variable=None):
        return tk.Entry(
            padre,
            textvariable=variable,
            font=("Segoe UI", 11),
            bg=self.entrada_color,
            fg=self.blanco,
            insertbackground=self.blanco,
            disabledbackground="#263449",
            disabledforeground=self.gris,
            relief="flat"
        )

    def boton(self, padre, texto, comando, color):
        return tk.Button(
            padre,
            text=texto,
            command=comando,
            bg=color,
            fg="white",
            activebackground=color,
            activeforeground="white",
            disabledforeground="#94A3B8",
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            cursor="hand2",
            padx=12,
            pady=7
        )

    def crear_interfaz(self):

        principal = tk.Frame(
            self.ventana,
            bg=self.fondo
        )

        principal.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=15
        )

        # Encabezado

        encabezado = tk.Frame(
            principal,
            bg=self.fondo
        )

        encabezado.pack(fill="x", pady=(0, 12))

        textos = tk.Frame(
            encabezado,
            bg=self.fondo
        )

        textos.pack(side="left")

        self.etiqueta(
            textos,
            "SISTEMA BANCARIO",
            23,
            negrita=True
        ).pack(anchor="w")

        self.etiqueta(
            textos,
            "Gestión inteligente de cuentas",
            10,
            self.gris
        ).pack(anchor="w")

        self.etiqueta(
            encabezado,
            "SISTEMA LOCAL",
            10,
            "#34D399",
            True
        ).pack(side="right")

        # Paneles superiores

        superior = tk.Frame(
            principal,
            bg=self.fondo
        )

        superior.pack(fill="x")

        superior.columnconfigure(0, weight=1)
        superior.columnconfigure(1, weight=1)

        apertura = tk.Frame(
            superior,
            bg=self.panel,
            padx=15,
            pady=10
        )

        apertura.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=(0, 6)
        )

        self.etiqueta(
            apertura,
            "Abrir cuenta",
            14,
            negrita=True
        ).pack(anchor="w")

        self.etiqueta(
            apertura,
            "Nombre completo del titular",
            10,
            self.gris
        ).pack(anchor="w", pady=(5, 4))

        self.nombre = self.entrada(apertura)
        self.nombre.pack(fill="x", ipady=5)

        self.boton(
            apertura,
            "Crear cuenta",
            self.crear_cuenta,
            self.azul
        ).pack(fill="x", pady=(8, 0))

        consulta = tk.Frame(
            superior,
            bg=self.panel,
            padx=15,
            pady=10
        )

        consulta.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=(6, 0)
        )

        self.etiqueta(
            consulta,
            "Consultar cuenta",
            14,
            negrita=True
        ).pack(anchor="w")

        self.etiqueta(
            consulta,
            "Número de cuenta",
            10,
            self.gris
        ).pack(anchor="w", pady=(5, 4))

        self.numero_var = tk.StringVar()

        self.numero = self.entrada(
            consulta,
            self.numero_var
        )

        self.numero.pack(fill="x", ipady=5)

        self.boton(
            consulta,
            "Buscar cuenta",
            self.buscar_cuenta,
            self.azul
        ).pack(fill="x", pady=(8, 0))

        # Panel de operaciones

        operaciones = tk.Frame(
            principal,
            bg=self.panel,
            padx=15,
            pady=12
        )

        operaciones.pack(fill="x", pady=12)

        operaciones.columnconfigure(0, weight=1)
        operaciones.columnconfigure(1, weight=1)

        informacion = tk.Frame(
            operaciones,
            bg=self.panel
        )

        informacion.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=(0, 15)
        )

        self.etiqueta(
            informacion,
            "Saldo disponible (MXN)",
            10,
            self.gris
        ).pack(anchor="w")

        self.saldo = self.etiqueta(
            informacion,
            "$0.00",
            30,
            "#34D399",
            True
        )

        self.saldo.pack(anchor="w")

        self.titular = self.etiqueta(
            informacion,
            "Ninguna cuenta seleccionada",
            10,
            self.gris
        )

        self.titular.config(
            wraplength=320,
            justify="left"
        )

        self.titular.pack(anchor="w")

        acciones = tk.Frame(
            operaciones,
            bg=self.panel
        )

        acciones.grid(
            row=0,
            column=1,
            sticky="nsew"
        )

        self.etiqueta(
            acciones,
            "Importe de la operación",
            10,
            self.gris
        ).pack(anchor="w", pady=(0, 5))

        self.importe = self.entrada(acciones)
        self.importe.pack(fill="x", ipady=6)

        botones = tk.Frame(
            acciones,
            bg=self.panel
        )

        botones.pack(fill="x", pady=(10, 0))

        self.btn_depositar = self.boton(
            botones,
            "Depositar",
            self.depositar,
            self.verde
        )

        self.btn_depositar.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 4)
        )

        self.btn_retirar = self.boton(
            botones,
            "Retirar",
            self.retirar,
            self.naranja
        )

        self.btn_retirar.pack(
            side="left",
            fill="x",
            expand=True,
            padx=4
        )

        self.boton(
            botones,
            "Limpiar",
            self.limpiar_seleccion,
            "#475569"
        ).pack(
            side="left",
            fill="x",
            expand=True,
            padx=(4, 0)
        )

        # Barra inferior de estado

        inferior = tk.Frame(
            principal,
            bg=self.fondo
        )

        inferior.pack(
            side="bottom",
            fill="x",
            pady=(8, 0)
        )

        self.estado = self.etiqueta(
            inferior,
            "Sistema listo para operar.",
            10,
            "#34D399"
        )

        self.estado.pack(side="left")

        self.etiqueta(
            inferior,
            "SQLite | v1.0",
            9,
            self.gris
        ).pack(side="right")

        # Historial de movimientos

        historial = tk.Frame(
            principal,
            bg=self.panel,
            padx=15,
            pady=12
        )

        historial.pack(
            fill="both",
            expand=True
        )

        cabecera = tk.Frame(
            historial,
            bg=self.panel
        )

        cabecera.pack(fill="x", pady=(0, 8))

        self.etiqueta(
            cabecera,
            "Historial de movimientos",
            14,
            negrita=True
        ).pack(side="left")

        self.contador = self.etiqueta(
            cabecera,
            "0 movimientos",
            10,
            self.gris
        )

        self.contador.pack(side="right")

        tabla = tk.Frame(
            historial,
            bg=self.panel
        )

        tabla.pack(fill="both", expand=True)

        columnas = (
            "fecha",
            "tipo",
            "importe",
            "saldo"
        )

        self.historial = ttk.Treeview(
            tabla,
            columns=columnas,
            show="headings",
            height=5
        )

        configuracion = [
            ("fecha", "Fecha y hora", 190),
            ("tipo", "Operación", 120),
            ("importe", "Importe (MXN)", 140),
            ("saldo", "Saldo (MXN)", 140)
        ]

        for columna, titulo, ancho in configuracion:

            self.historial.heading(
                columna,
                text=titulo
            )

            self.historial.column(
                columna,
                width=ancho,
                minwidth=90,
                anchor="center"
            )

        self.historial.tag_configure(
            "deposito",
            foreground="#34D399"
        )

        self.historial.tag_configure(
            "retiro",
            foreground="#FBBF24"
        )

        barra = ttk.Scrollbar(
            tabla,
            orient="vertical",
            command=self.historial.yview
        )

        self.historial.configure(
            yscrollcommand=barra.set
        )

        barra.pack(side="right", fill="y")

        self.historial.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.habilitar_operaciones(False)

        self.numero_var.trace_add(
            "write",
            self.numero_modificado
        )

        self.nombre.bind(
            "<Return>",
            lambda evento: self.crear_cuenta()
        )

        self.numero.bind(
            "<Return>",
            lambda evento: self.buscar_cuenta()
        )

        self.nombre.focus_set()

    def formato_dinero(self, centavos):
        cantidad = Decimal(centavos) / 100
        return f"${cantidad:,.2f}"

    def habilitar_operaciones(self, habilitar):
        estado = "normal" if habilitar else "disabled"

        self.btn_depositar.config(
            state=estado,
            bg=self.verde if habilitar else "#334155"
        )

        self.btn_retirar.config(
            state=estado,
            bg=self.naranja if habilitar else "#334155"
        )

        self.importe.config(state=estado)

    def mostrar_estado(self, mensaje, error=False):
        self.estado.config(
            text=mensaje,
            fg="#F87171" if error else "#34D399"
        )

    def mostrar_error(self, error):
        self.mostrar_estado(str(error), True)

        messagebox.showerror(
            "Sistema Bancario",
            str(error),
            parent=self.ventana
        )

    def numero_modificado(self, *args):
        numero = self.numero_var.get().strip()

        if (
            self.cuenta_actual is not None
            and numero != self.cuenta_actual
        ):
            self.limpiar_cuenta()

            self.mostrar_estado(
                "Busca la cuenta antes de operar."
            )

    def crear_cuenta(self):
        try:
            numero = self.banco.abrir_cuenta(
                self.nombre.get()
            )

            self.numero_var.set(numero)
            self.nombre.delete(0, tk.END)

            self.cargar_cuenta(numero)

            self.mostrar_estado(
                f"Cuenta {numero} creada correctamente."
            )

            messagebox.showinfo(
                "Cuenta creada",
                f"Número de cuenta: {numero}\n"
                "Saldo inicial: $0.00",
                parent=self.ventana
            )

        except (ValueError, sqlite3.Error) as error:
            self.mostrar_error(error)

    def buscar_cuenta(self):
        try:
            numero = self.numero_var.get().strip()

            if not numero:
                raise ValueError(
                    "Ingresa el número de cuenta."
                )

            self.cargar_cuenta(numero)

            self.mostrar_estado(
                f"Cuenta {numero} localizada correctamente."
            )

        except (ValueError, sqlite3.Error) as error:
            self.limpiar_cuenta()
            self.mostrar_error(error)

    def limpiar_cuenta(self):
        self.cuenta_actual = None

        self.saldo.config(text="$0.00")

        self.titular.config(
            text="Ninguna cuenta seleccionada"
        )

        self.contador.config(
            text="0 movimientos"
        )

        for fila in self.historial.get_children():
            self.historial.delete(fila)

        self.importe.config(state="normal")
        self.importe.delete(0, tk.END)

        self.habilitar_operaciones(False)

    def limpiar_seleccion(self):
        self.limpiar_cuenta()
        self.numero_var.set("")
        self.nombre.delete(0, tk.END)

        self.mostrar_estado(
            "Selección limpiada correctamente."
        )

        self.nombre.focus_set()

    def cargar_cuenta(self, numero):
        cuenta = self.banco.buscar_cuenta(numero)

        movimientos = self.banco.consultar_historial(
            numero
        )

        if self.cuenta_actual != cuenta["numero_cuenta"]:
            self.importe.config(state="normal")
            self.importe.delete(0, tk.END)

        self.cuenta_actual = cuenta["numero_cuenta"]

        self.saldo.config(
            text=self.formato_dinero(cuenta["saldo"])
        )

        self.titular.config(
            text=(
                f"Titular: {cuenta['titular']}\n"
                f"Cuenta: {cuenta['numero_cuenta']}"
            )
        )

        for fila in self.historial.get_children():
            self.historial.delete(fila)

        for movimiento in movimientos:

            es_deposito = movimiento["tipo"] == "Deposito"

            tipo = "Depósito" if es_deposito else "Retiro"
            signo = "+" if es_deposito else "-"
            etiqueta = "deposito" if es_deposito else "retiro"

            self.historial.insert(
                "",
                "end",
                values=(
                    movimiento["fecha"],
                    tipo,
                    signo + self.formato_dinero(
                        movimiento["importe"]
                    ),
                    self.formato_dinero(
                        movimiento["saldo_resultante"]
                    )
                ),
                tags=(etiqueta,)
            )

        cantidad = len(movimientos)

        self.contador.config(
            text=(
                f"{cantidad} movimiento"
                if cantidad == 1
                else f"{cantidad} movimientos"
            )
        )

        self.habilitar_operaciones(True)

    def depositar(self):
        self.procesar_operacion("Deposito")

    def retirar(self):
        self.procesar_operacion("Retiro")

    def procesar_operacion(self, tipo):
        try:
            if self.cuenta_actual is None:
                raise ValueError(
                    "Selecciona una cuenta primero."
                )

            if self.numero_var.get().strip() != self.cuenta_actual:
                self.limpiar_cuenta()

                raise ValueError(
                    "Debes consultar la cuenta antes de operar."
                )

            importe = self.importe.get()

            if tipo == "Deposito":

                self.banco.depositar(
                    self.cuenta_actual,
                    importe
                )

                mensaje = "Depósito realizado correctamente."

            else:

                self.banco.retirar(
                    self.cuenta_actual,
                    importe
                )

                mensaje = "Retiro realizado correctamente."

            self.importe.delete(0, tk.END)

            self.cargar_cuenta(
                self.cuenta_actual
            )

            self.mostrar_estado(mensaje)

            messagebox.showinfo(
                "Operación exitosa",
                mensaje,
                parent=self.ventana
            )

        except (ValueError, sqlite3.Error) as error:
            self.mostrar_error(error)


if __name__ == "__main__":
    ventana = tk.Tk()
    aplicacion = InterfazBanco(ventana)
    ventana.mainloop()
