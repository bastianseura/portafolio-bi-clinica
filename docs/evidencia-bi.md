# Alcance y evidencia del proyecto BI

La revisión cruzó la entrega consolidada del modelo con la guía y la auditoría de Looker Studio del 18 de octubre de 2026, y con capturas de los seis paneles tomadas el 9 de diciembre de 2026. Las capturas muestran la implementación visual. El modelo, su diccionario y los resultados de pruebas respaldan las reglas de cálculo.

El panel de calidad de la captura de diciembre mostraba fechas de información distintas para bancos, Medilink y liquidaciones. Esto permite distinguir la fecha de consulta del tablero del corte efectivo de cada fuente.

## Los seis paneles del piloto

Se usan los títulos visibles en la guía de octubre. Las tablas se nombran según el modelo consolidado.

| Panel | Decisión que apoya | Ejemplos de tablas del modelo |
| --- | --- | --- |
| **01 · Resumen Financiero** | Priorizar pagos, alertas y temas para revisión. | `01_RESUMEN_EJECUTIVO`, `05_FORECAST`, `07_RIESGOS_ALERTAS` |
| **02 · Caja y Flujo** | Revisar el saldo disponible y explicar semanas de entradas o salidas altas. | `02_CAJA_DIARIA`, `02A_CAJA_CONSOLIDADA`, `06_ORIGEN_USO` |
| **03 · Recaudación y Conciliación** | Comparar cobros por medio de pago y priorizar meses con transferencias pendientes. | `03_RECAUDACION_CONCILIACION`, `03A_RECAUDACION_MENSUAL`, `03B_RECAUDACION_RESUMEN`, `03C_ESTADO_CANALES` |
| **04 · Compromisos y Proyección** | Ordenar el calendario de pagos y evaluar escenarios de liquidez a 30, 60 y 90 días. | `04_OBLIGACIONES`, `05_FORECAST`, `07_RIESGOS_ALERTAS` |
| **05 · Origen y Uso de Fondos** | Entender cuánto proviene de la operación, el financiamiento y los aportes, y dónde se usan los recursos. | `06_ORIGEN_USO` |
| **06 · Control y Calidad de Datos** | Revisar el corte efectivo por fuente, la cobertura y los controles que requieren atención. | `08_CALIDAD_DATOS`, `07_RIESGOS_ALERTAS`, `13_METADATA` |

## Correspondencia con la demostración

| Aspecto | Proyecto original | Demostración pública |
| --- | --- | --- |
| **Recaudación** | El panel documentado mostraba el total bruto y su evolución por canal. La fuente consolidada distingue bruto, devoluciones y neto. | La vista destaca el neto. El desglose muestra bruto, devoluciones y neto para el mes elegido. |
| **Conciliación** | El tablero compara transferencias registradas, identificadas y pendientes por mes. El modelo también documenta criterios y estados por canal, además de reglas para confirmaciones manuales. | Incluye la comparación mensual y una tabla de pagos ficticios del mes elegido. El cruce se simplifica a una coincidencia de referencia y monto. |
| **Caja** | El tablero muestra saldos diarios y flujos por período. El modelo preserva huecos cuando falta cobertura bancaria y distingue el saldo consolidado del saldo parcial. | Los meses ficticios tienen cobertura completa. La vista ofrece cortes dentro del mes y separa el saldo del flujo externo. |
| **Proyección** | Resumen financiero y compromisos presentaban horizontes de 30, 60 y 90 días, escenarios esperado y exigente, y caja requerida. La proyección se mantenía en validación. | Resumen y compromisos comparan los mismos horizontes sobre un calendario diario sintético con supuestos explícitos. |
| **Origen y uso** | Distinguía operación, financiamiento y aportes, y representaba usos económicos que incluían eventos de tarjetas y otros componentes. | Muestra la composición por origen y destino de los flujos bancarios externos ficticios. |
| **Calidad** | Mostraba cortes por fuente, observaciones y controles por etapa. | Expone la última observación de cada fuente ficticia y las comprobaciones calculadas para el mes elegido. |

## Trazabilidad de tres indicadores

| Indicador | Dónde se define en la fuente original | Regla de lectura |
| --- | --- | --- |
| **Cobertura de transferencias por monto** | `03B_RECAUDACION_RESUMEN` · `COBERTURA_TRANSFERENCIAS_MONTO` | Monto identificado sobre monto total de transferencias evaluadas. La cobertura por cantidad tiene su propio indicador. |
| **Saldo consolidado disponible** | `02A_CAJA_CONSOLIDADA` · `saldo_disponible_consolidado_clp` | Última fecha con saldo consolidado respaldado. El flujo externo se agrega por período. |
| **Corte y estado de controles** | `08_CALIDAD_DATOS` · `fecha_corte_banco`, `fecha_corte_medilink`, `fecha_corte_liquidaciones`, `bloquea_publicacion` | La fecha efectiva de cada fuente y los controles de publicación se leen junto al estado del modelo. |

## Ejemplos de controles ejecutados en la entrega original

- Los pagos positivos reconstruyen el bruto. Las devoluciones se mantienen en el resumen neto y sus importes se contrastan con la fuente.
- Un hueco de cartola mantiene el saldo consolidado vacío y permite conservar el saldo parcial como indicador separado.
- Los saldos duplicados por cuenta y fecha, y los importes obligatorios ausentes, bloquean la publicación.
- El Excel y los CSV coinciden en filas, columnas e identificadores. Una entrega incompleta conserva la versión previamente validada.

Documentación de respaldo consultada · Guía de los seis paneles v1.1, auditoría del tablero del 18 de octubre de 2026, seis capturas del 9 de diciembre de 2026, matriz de paneles y resultados de validación del H09. Las vistas y las imágenes de este repositorio usan cifras ficticias.
