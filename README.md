
# Sistema Bancario

## Descripción

Aplicación de escritorio desarrollada en Python,
utilizando Tkinter y SQLite, que permite administrar
cuentas bancarias y realizar operaciones de depósito,
retiro y consulta de movimientos.

Proyecto final de Programación Orientada a Objetos.

## Características

- Apertura de cuentas bancarias.
- Generación de números de cuenta únicos.
- Consulta de cuentas y saldos.
- Depósitos y retiros.
- Validación de importes y fondos disponibles.
- Historial de movimientos bancarios.
- Persistencia de información mediante SQLite.
- Interfaz gráfica con tema oscuro.

## Tecnologías utilizadas

- Python 3
- Tkinter
- SQLite
- PyCharm
- Programación Orientada a Objetos

## Requisitos

- Python 3 instalado.
- Tkinter disponible en la instalación de Python.
- Computadora con Windows, Linux o macOS.

No se requieren paquetes externos.

## Instalación y ejecución

1. Descargar o clonar el repositorio.
2. Abrir la carpeta del proyecto en PyCharm.
3. Seleccionar un intérprete de Python 3.
4. Ejecutar el archivo interfaz.py.

También se puede ejecutar desde una terminal:

    python interfaz.py

La base de datos banco.db se genera automáticamente
si no existe.

## Arquitectura del sistema

### Clase BaseDatos

Administra la conexión con SQLite y la creación
de las tablas de cuentas y movimientos.

### Clase Banco

Contiene las reglas bancarias, apertura de cuentas,
validación de importes, depósitos, retiros y consultas.

### Clase InterfazBanco

Administra las ventanas, formularios, botones,
mensajes y presentación de los movimientos.

## Integridad de los datos

Los importes monetarios se almacenan en centavos
enteros para evitar errores de precisión.

El saldo y los movimientos se actualizan mediante
transacciones SQLite.

Las operaciones rechazadas no modifican el saldo
ni el historial de movimientos.

## Resultados de las pruebas

- Pruebas de lógica bancaria: 14/14 PASS.
- Pruebas funcionales: 14/14 PASS.
- Pruebas de interfaz final: 12/12 PASS.

## Finalidad

Proyecto académico desarrollado con datos ficticios
para demostrar la aplicación de la programación
orientada a objetos y las bases de datos.
