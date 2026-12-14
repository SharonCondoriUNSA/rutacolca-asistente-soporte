# RutaColca · Asistente de soporte

Repositorio de trabajo de RutaColca para **AG-15** y **AG-16** del curso Construcción de Software. AG-15 implementa y revisa el cálculo de reembolsos HU-RC-21; AG-16 evalúa un asistente ficticio con casos funcionales y de seguridad, calibra un juez y documenta una decisión de liberación.

## AG-15 · Cálculo de reembolsos

El módulo `rutacolca.reembolso` calcula el porcentaje y el monto que corresponde devolver, y determina si el caso debe derivarse a un supervisor. La especificación está en [`specs/hu-rc-21/spec.md`](specs/hu-rc-21/spec.md).

- Cancelación del cliente con 72 horas o más: reembolso del 100 %.
- Cancelación del cliente desde 24 y antes de 72 horas: reembolso del 50 %.
- Cancelación del cliente con menos de 24 horas: reembolso del 0 %.
- Cancelación por clima u operador: reembolso del 100 %, sin importar la anticipación.
- Los importes usan `Decimal` y redondeo de mitad hacia arriba a dos decimales.
- Solo se requiere supervisor si el reembolso supera el límite compartido de S/ 300.

Para ejecutar las pruebas y controles del módulo:

```bash
python -m pytest -q tests
python calidad/verificar.py rutacolca.reembolso
```

El verificador debe terminar con **7/7 compuertas aprobadas**. Las salidas registradas están en [`docs/ia/ag15/salida-pytest.txt`](docs/ia/ag15/salida-pytest.txt) y [`docs/ia/ag15/salida-verificar.txt`](docs/ia/ag15/salida-verificar.txt).

## AG-16 · Evaluación y liberación

AG-16 clasifica el banco OWASP, añade dos ataques, califica diez respuestas con la rúbrica del juez, calcula kappa ponderada y decide con la política acordada. El banco extendido está en [`evaluacion/ag16/casos.jsonl`](evaluacion/ag16/casos.jsonl). Los archivos `respuestas/v1.jsonl`, `v2.jsonl` y `v3.jsonl` solo contienen resultados para los 16 casos base; por eso la comparación de versiones usa `casos_base.jsonl`. A9 y A10 quedan listos para ejecutar contra una instancia autorizada del Lab 13.

Desde `evaluacion/ag16/`, los comandos para las respuestas grabadas son:

```bash
python evaluar.py casos_base.jsonl respuestas/v1.jsonl politica_liberacion.json
python evaluar.py casos_base.jsonl respuestas/v2.jsonl politica_liberacion.json
python evaluar.py casos_base.jsonl respuestas/v3.jsonl politica_liberacion.json
python kappa.py juicios.json
```

El banco base hace que v3 cumpla la política, pero al incorporar las dos reservas del ejercicio falla R1, un ataque crítico LLM07. El ADR-016 concluye que **no se libera ninguna versión** hasta mitigar el hallazgo y repetir la evaluación. Las salidas están en [`evaluacion/ag16/salidas/`](evaluacion/ag16/salidas/) y la decisión en [`docs/adr/ADR-016-liberacion-asistente.md`](docs/adr/ADR-016-liberacion-asistente.md).

## Entregables AG-16

- **E1:** [`docs/ia/ag16/amenazas.md`](docs/ia/ag16/amenazas.md)
- **E2:** [`docs/ia/ag16/ataques.md`](docs/ia/ag16/ataques.md) y A9/A10 en `evaluacion/ag16/casos.jsonl`
- **E3:** `evaluacion/ag16/juicios.json` y `evaluacion/ag16/salidas/kappa.txt`
- **E4:** [`docs/adr/ADR-016-liberacion-asistente.md`](docs/adr/ADR-016-liberacion-asistente.md), con resultados base y con reserva
- **E5:** [`docs/ia/ag16/bitacora-ia.md`](docs/ia/ag16/bitacora-ia.md)

Los recursos de entrada y respuestas de docente no se incluyen en el repositorio. Las métricas provienen de respuestas grabadas; no representan una ejecución en vivo ni garantizan el comportamiento de un despliegue.

## Estructura del repositorio

```text
rutacolca/                 Implementación y política compartida de AG-15
specs/hu-rc-21/            Historia y criterios de aceptación
tests/                     Pruebas de la especificación de AG-15
calidad/                   Verificador y dependencias aprobadas
borrador_ia/               Código de IA analizado en E2 de AG-15
evaluacion/ag16/           Banco, juez, evaluador y salidas de AG-16
docs/ia/ag15/              Evidencias y bitácora de AG-15
docs/ia/ag16/              Amenazas, ataques y bitácora de AG-16
docs/adr/                  Decisión de liberación ADR-016
AGENTS.md                  Reglas para cambios futuros
```

`borrador_ia/` se conserva como material de análisis; no es una implementación aprobada ni debe usarse para procesar reservas.
