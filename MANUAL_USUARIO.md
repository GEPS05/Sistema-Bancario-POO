
# Manual de usuario - Sistema Bancario

## 1. Introducción

El Sistema Bancario es una aplicación de escritorio
que permite registrar cuentas, consultar saldos,
realizar depósitos y retiros y visualizar el
historial de movimientos.

## 2. Iniciar la aplicación

Ejecutar el archivo interfaz.py desde PyCharm.

La aplicación se conectará automáticamente a la
base de datos SQLite.

## 3. Crear una cuenta

1. Escribir el nombre completo del titular.
2. Presionar el botón Crear cuenta.
3. Consultar el número de cuenta generado.
4. Verificar que el saldo inicial sea de $0.00.

## 4. Consultar una cuenta

1. Escribir el número de cuenta.
2. Presionar el botón Buscar cuenta.
3. Consultar el titular, saldo e historial.

## 5. Realizar un depósito

1. Crear o buscar una cuenta bancaria.
2. Escribir el importe que se desea depositar.
3. Presionar el botón Depositar.
4. Aceptar el mensaje de confirmación.
5. Verificar el saldo y el historial actualizado.

## 6. Realizar un retiro

1. Seleccionar una cuenta bancaria.
2. Escribir el importe que se desea retirar.
3. Presionar el botón Retirar.
4. Aceptar el mensaje de confirmación.
5. Verificar el nuevo saldo disponible.

El importe no debe superar el saldo disponible.

## 7. Consultar movimientos

El historial muestra:

- Fecha y hora.
- Tipo de operación.
- Importe.
- Saldo resultante.

Los depósitos aparecen en color verde y los
retiros en color amarillo.

## 8. Limpiar selección

Presionar el botón Limpiar para eliminar la
selección actual de la interfaz.

Esta función no elimina cuentas ni movimientos
de la base de datos.

## 9. Validaciones

El sistema rechaza:

- Nombres incompletos.
- Cuentas inexistentes.
- Importes negativos o iguales a cero.
- Importes con más de dos decimales.
- Importes con caracteres no numéricos.
- Retiros superiores al saldo disponible.

## 10. Cerrar la aplicación

Presionar el botón de cierre de la ventana.

La información permanece almacenada en SQLite
y estará disponible al ejecutar nuevamente
la aplicación.
