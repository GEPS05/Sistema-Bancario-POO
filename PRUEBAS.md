
# Evidencia de pruebas - Sistema Bancario

## Objetivo

Comprobar el funcionamiento de las operaciones
bancarias, las validaciones, la interfaz gráfica
y la persistencia de información.

## Pruebas obligatorias

| Prueba | Resultado esperado | Resultado obtenido | Estado |
|---|---|---|---|
| Crear cuenta | Saldo $0.00 | Saldo $0.00 | PASS |
| Depositar $1000 | Saldo $1000.00 | Saldo $1000.00 | PASS |
| Retirar $350 | Saldo $650.00 | Saldo $650.00 | PASS |
| Retirar $700 | Operación rechazada | Saldo insuficiente | PASS |
| Depositar -100 | Operación rechazada | Importe inválido | PASS |
| Verificar saldo | Saldo $650.00 | Saldo $650.00 | PASS |
| Verificar historial | Dos movimientos | Dos movimientos | PASS |
| Reiniciar aplicación | Conservar información | Datos conservados | PASS |
| Retirar $650 | Saldo $0.00 | Saldo $0.00 | PASS |
| Historial final | Tres movimientos | Tres movimientos | PASS |

## Pruebas adicionales

| Prueba | Estado |
|---|---|
| Rechazo de nombre incompleto | PASS |
| Rechazo de cuenta inexistente | PASS |
| Rechazo de importe cero | PASS |
| Rechazo de caracteres inválidos | PASS |
| Rechazo de más de dos decimales | PASS |
| Generación de cuentas únicas | PASS |
| Contador de movimientos | PASS |
| Botón Limpiar | PASS |
| Protección al cambiar de cuenta | PASS |
| Persistencia de datos | PASS |

## Resultados generales

- Lógica bancaria: 14/14 PASS.
- Pruebas funcionales: 14/14 PASS.
- Interfaz gráfica final: 12/12 PASS.

Total: 40/40 comprobaciones aprobadas
en las tres etapas de validación.

## Conclusión

Las pruebas realizadas permitieron comprobar que
el sistema bancario funciona correctamente.

Las operaciones válidas actualizan el saldo y
el historial, mientras que las operaciones
rechazadas conservan la información existente.

La aplicación mantiene los datos después de
reiniciar y permite realizar las operaciones
bancarias mediante una interfaz gráfica.
