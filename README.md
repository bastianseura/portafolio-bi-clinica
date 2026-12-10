# Control financiero ejecutivo para una clínica

**Consultoría independiente de Datos y BI · Bastián Seura González · BAEMI SpA · 2026**

Los cobros de la clínica se registraban en Medilink. Los abonos, cargos y saldos estaban en cartolas, estados de tarjetas y planillas administrativas. Integré esas fuentes para medir cuánto se recauda por canal, identificar transferencias que requieren revisión y anticipar qué compromisos pueden tensionar la caja.

Construí el flujo de preparación en **Python y Google Colab**, definí reglas de conciliación y clasificación económica, y desarrollé el tablero ejecutivo en **Looker Studio** con datos de Google Sheets. La entrega consolidada documenta **9 etapas**, **24 tablas BI** y **41 pruebas aprobadas en la capa de publicación BI**.

[Descargar la demo de seis vistas](demo.html) · [Consultar la planilla](datos/demo_clinica.xlsx) · [Explorar la evidencia del piloto](docs/evidencia-bi.md)

![Resumen financiero de la demostración con datos ficticios, caja al cierre, flujo a 30 días, compromisos y escenarios de liquidez.](img/resumen.png)

## Qué construí

| Parte del trabajo | Decisión aplicada |
| --- | --- |
| **Integración y conciliación** | Relacioné cobros de Medilink con abonos bancarios. Conservé los pendientes para revisión y mantuve por separado los estados de tarjetas, portal y otros canales. |
| **Caja y clasificación económica** | Distinguí recaudación, financiamiento y aportes. Excluí traspasos internos del flujo externo y publiqué el saldo consolidado solo con cobertura de las cuentas al mismo corte. |
| **Proyección y calidad de datos** | Organicé compromisos y escenarios para distintos horizontes. Dejé visibles los supuestos, la fecha de referencia de cada fuente y los controles que condicionan la publicación. |

La [metodología](docs/metodologia.md) describe el flujo y la validación. El [mapa de evidencia](docs/evidencia-bi.md) relaciona los seis paneles originales con tablas de la capa BI.

## Tres ejemplos de decisiones

Todas las cifras de esta sección son **ficticias**. La demo reproduce las preguntas del piloto con reglas simplificadas y archivos que se pueden inspeccionar.

1. **Priorizar diferencias de recaudación.** En mayo, $9 millones de $12 millones en transferencias aparecen identificados. Dos pagos concentran el **82,7 %** del total pendiente. El detalle permite ordenar la revisión por monto y antigüedad. [Vista de recaudación](img/recaudacion.png)
2. **Explicar el movimiento de caja.** El saldo sube de **$3,66 a $6,02 millones**. Sin embargo, entre los días 22 y 31 las salidas superan a las entradas en **$3,59 millones**. Clasificar cada movimiento permite explicar qué ocurrió durante el mes y cuánto del flujo provino de financiamiento y aportes. [Vista de caja](img/caja.png)
3. **Anticipar presión de liquidez.** El escenario base a 30 días termina con **+$0,49 millones** de flujo acumulado y requiere **$12,40 millones** de caja inicial para cubrir el déficit máximo dentro del período. El escenario exigente aumenta esa necesidad a **$14,20 millones**. La trayectoria ayuda a decidir cuándo hace falta caja, además de cuánto queda al final.

## Una validación que cambió el tablero

En la entrega real, varios indicadores aparecían en cero por una diferencia entre los nombres que leía el modelo y los estados de origen. Corregí la correspondencia y validé los resultados contra los datos de entrada. El control bloquea la publicación ante una métrica obligatoria ausente. En caja, los huecos de cobertura se conservan vacíos para evitar interpretar falta de respaldo como saldo cero.

## Cómo revisar el trabajo

1. Descarga el repositorio y abre `demo.html` en el navegador. Elige un mes y navega entre resumen, caja, recaudación, compromisos, origen de fondos y calidad.
2. Abre [el Excel](datos/demo_clinica.xlsx) para seguir los indicadores históricos hasta los pagos y movimientos bancarios. El [diccionario](docs/indicadores.md) indica qué se suma, qué se consulta al corte y qué base usa cada proporción.
3. Ejecuta el comando desde la raíz. El script recalcula los principales resultados desde los CSV ficticios y los contrasta con los valores del HTML. Requiere Python 3 y su biblioteca estándar.

```bash
python3 verificar_demo.py
```

Los insumos incluyen [pagos](datos/pagos.csv), [movimientos bancarios](datos/banco.csv), [enlaces de conciliación](datos/conciliacion.csv) y [flujos diarios de los escenarios](datos/escenarios.csv). La simulación usa un calendario de 30 días repetido con supuestos explícitos de ingresos y pagos. En el piloto real, los escenarios se mantuvieron en validación.
