# Diccionario de indicadores

Los datos de la demostración son ficticios. Los cuatro meses están completos, con corte al último día de cada mes. Los montos están en pesos chilenos (CLP).

| Indicador | Cálculo | Grano y fuente |
| --- | --- | --- |
| Recaudación neta | Total de cobros menos devoluciones. Se puede desglosar por medio de pago. | Fecha y medio del pago o devolución, hoja **Pagos**. |
| Transferencias registradas | Suma del monto de los cobros registrados con medio transferencia. | Mes del pago, hoja **Conciliacion**. |
| Porcentaje conciliado | Monto de transferencias conciliadas dividido por monto de transferencias registradas. Si el denominador es cero, el indicador queda vacío. | Mes del pago, hoja **Conciliacion**. |
| Monto pendiente | Suma del monto de las transferencias sin abono asociado. La antigüedad es la diferencia en días entre la fecha de corte y la fecha de pago. | Pago, hoja **Conciliacion**, incluida la columna **Días al corte**. |
| Entradas y salidas externas | Suma de abonos y valor absoluto de cargos, respectivamente. Se excluyen ambas partes de cada traspaso entre cuentas propias. | Fecha de contabilización del movimiento, hoja **Banco**. |
| Flujo externo neto | Entradas externas menos salidas externas del período. | Mes bancario, hoja **Resumen**. |
| Saldo al cierre | Saldo inicial del mes más flujo externo neto. El saldo inicial de febrero es un supuesto ficticio de $5.800.000. | Cierre mensual de la caja consolidada, hoja **Resumen**. |
| Origen de entradas | Abonos externos clasificados en recaudación, financiamiento y aportes. La participación usa el total de entradas externas como denominador. | Movimiento bancario, hojas **Banco** y **Resumen**. |
| Flujo previsto | Ingresos previstos menos pagos previstos, acumulados al horizonte elegido. | Día, período de referencia y escenario, archivo `datos/escenarios.csv`. |
| Caja inicial requerida | Monto necesario para cubrir el máximo déficit acumulado del escenario dentro del horizonte. Cuando el flujo acumulado se mantiene en cero o positivo, su valor es cero. | Día, período de referencia y escenario, archivo `datos/escenarios.csv`. |

## Alcance de la conciliación

La demo ilustra un cruce uno a uno por referencia y monto. Los estados muestran si se encontró el abono asociado. Las transferencias pendientes se mantienen en el denominador para que el indicador muestre la cobertura del cruce. La recaudación del sistema clínico usa cobros y devoluciones. La vista bancaria usa depósitos efectivamente registrados, incluidas liquidaciones de medios de pago netas de comisión.

## Controles de la planilla

- La recaudación neta coincide con la suma por medio de pago.
- El monto de transferencias registradas se explica por los montos conciliados y pendientes.
- Recaudación bancaria, financiamiento y aportes explican las entradas externas.
- El cierre de cada mes sirve como saldo inicial del mes siguiente.
