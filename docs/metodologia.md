# Metodología y controles del proyecto

El piloto de consultoría integró cartolas bancarias, Medilink, tarjetas y planillas administrativas. La entrega consolidada organizó el procesamiento en nueve etapas y preparó una fuente de 24 tablas para alimentar la reportería. El tablero del piloto se desarrolló en Looker Studio. Las seis vistas de este repositorio adaptan sus preguntas de negocio con datos ficticios.

## Del dato al indicador

| Etapas | Qué resuelven | Qué queda disponible para BI |
| --- | --- | --- |
| **H01–H04 · Preparación** | Normalizan movimientos bancarios, clasificaciones, eventos de tarjetas y datos de Medilink. | Movimientos y pagos con identificadores y fechas trazables. |
| **H05 · Conciliación** | Evalúa coincidencias entre recaudación y abonos. Valida referencias, montos, fechas y exclusividad al aplicar confirmaciones manuales. | Montos identificados y pendientes, con respaldo o motivo de revisión. |
| **H06–H08 · Gestión financiera** | Integra prepagos, prestaciones, obligaciones, caja y escenarios de liquidez. | Flujo externo, saldo con cobertura, compromisos de calendario y escenarios de referencia. |
| **H09 · Modelo BI** | Publica las tablas, el diccionario y el contrato de métricas. Verifica la coherencia con los datos de origen. | 24 tablas en Excel y CSV para las vistas ejecutivas y de calidad de datos. |

## Decisiones de modelado

**Recaudación.** Una diferencia en los nombres de campos y estados dejaba indicadores en cero. Se corrigió la lectura y se incorporaron controles contra los totales de origen. Las transferencias pendientes permanecen dentro del universo evaluado y la tasa de conciliación usa exclusivamente ese medio de pago.

**Caja.** El saldo consolidado toma la última fecha común con respaldo para todas las cuentas incluidas. Los períodos sin cobertura conservan el dato vacío. El saldo se consulta a una fecha y los flujos se suman en el período. Los traspasos internos se excluyen del flujo externo.

**Compromisos y escenarios.** Las obligaciones con saldo conocido se presentan por separado del calendario proyectado. La proyección del piloto se mantuvo en validación, con distintos escenarios y sus supuestos.

**Publicación.** La consolidación comprueba que las entradas y resultados previos estén vigentes. Si faltan métricas obligatorias o la publicación queda incompleta, se conserva la entrega anterior. El informe de validación registra 41 pruebas aprobadas para H09, incluidas pruebas de cifras de origen, fechas, duplicados, cobertura y reglas de agregación.

## Cómo se calcula la proyección pública

El escenario base estima los ingresos de cada bloque de 30 días como la recaudación bancaria del mes elegido más 3 %. Reparte el total en cinco abonos. Los compromisos operacionales se repiten cada 30 días. Ambos escenarios parten al día siguiente del cierre elegido.

El escenario exigente reduce 15 % los ingresos previstos para los días 22 a 28 y suma un pago contingente el día 23. Los horizontes de 30, 60 y 90 días usan el mismo calendario. La caja inicial requerida corresponde al valor absoluto del punto más bajo del flujo acumulado si este es negativo. La cifra se calcula antes de incorporar el saldo al cierre.

El archivo `datos/escenarios.csv` conserva los flujos diarios de ambos escenarios. El script `verificar_demo.py` comprueba que los importes diarios correspondan a los supuestos y que los flujos, totales y requerimientos de caja coincidan con los indicadores de la demo.
