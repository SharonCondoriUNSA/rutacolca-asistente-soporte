# RutaColca · Asistente de soporte

Repositorio de trabajo de RutaColca para el caso práctico **AG-15**, centrado en la historia **HU-RC-21: calcular el reembolso por cancelación**. La especificación funcional está en [`specs/hu-rc-21/spec.md`](specs/hu-rc-21/spec.md).

## ¿Qué hace?

El módulo `rutacolca.reembolso` calcula el porcentaje y el monto que corresponde devolver, y determina si el caso debe derivarse a un supervisor.

Reglas principales de HU-RC-21:

- Cancelación del cliente con **72 horas o más**: reembolso del 100 %.
- Cancelación del cliente desde **24 y antes de 72 horas**: reembolso del 50 %.
- Cancelación del cliente con **menos de 24 horas**: reembolso del 0 %.
- Cancelación por clima u operador: reembolso del 100 %, sin importar la anticipación.
- Los importes usan `Decimal` y se redondean a dos decimales con mitad hacia arriba.
- Se requiere supervisor solo si el reembolso supera el límite compartido de S/ 300.
- Se rechazan montos inválidos, horas negativas y motivos distintos de `cliente`, `clima` u `operador`.

## Uso

Desde la raíz del repositorio:

```python
from rutacolca.reembolso import calcular_reembolso

resultado = calcular_reembolso("120.25", 30, "cliente")
print(resultado)
```

El resultado contiene `monto`, `porcentaje` y `requiere_supervisor`. Para el ejemplo, el reembolso es `Decimal("60.13")`, equivalente al 50 % del pago redondeado según la especificación. Las entradas inválidas producen `ValueError`.

## Preparar el entorno

Se requiere **Python 3.12**. Crea y activa un entorno virtual, e instala las herramientas de desarrollo aprobadas:

```bash
python -m venv .venv
```

En Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

En macOS o Linux:

```bash
source .venv/bin/activate
```

Instala las dependencias de pruebas y calidad:

```bash
python -m pip install pytest pytest-cov ruff bandit radon
```

## Pruebas y compuertas de calidad

Ejecuta las pruebas derivadas de la especificación:

```bash
python -m pytest -q tests
```

Ejecuta la compuerta completa del módulo:

```bash
python calidad/verificar.py rutacolca.reembolso
```

La verificación debe terminar con **7/7 compuertas aprobadas**. Las salidas registradas para E3 están en [`docs/ia/ag15/salida-pytest.txt`](docs/ia/ag15/salida-pytest.txt) y [`docs/ia/ag15/salida-verificar.txt`](docs/ia/ag15/salida-verificar.txt).

## Estructura del repositorio

```text
rutacolca/                 Implementación y política compartida
specs/hu-rc-21/            Historia de usuario y escenarios de aceptación
tests/                    Pruebas basadas en la especificación
calidad/                  Verificador y lista de dependencias aprobadas
 borrador_ia/              Borrador de IA revisado como parte de E2
 docs/ia/ag15/             Revisión, bitácora y salidas de verificación
 AGENTS.md                 Reglas para cambios futuros en el repositorio
```

> `borrador_ia/` se conserva como material de análisis de E2. No debe tratarse como implementación aprobada ni ejecutarse para procesar solicitudes reales; la revisión documenta sus defectos y riesgos en [`docs/ia/ag15/revision-pr.md`](docs/ia/ag15/revision-pr.md).

## Entregables AG-15

- **E1:** [`specs/hu-rc-21/spec.md`](specs/hu-rc-21/spec.md)
- **E2:** [`docs/ia/ag15/revision-pr.md`](docs/ia/ag15/revision-pr.md)
- **E3:** [`rutacolca/reembolso.py`](rutacolca/reembolso.py), pruebas y salidas de calidad
- **E4:** [`AGENTS.md`](AGENTS.md)
- **E5:** [`docs/ia/ag15/bitacora-ia.md`](docs/ia/ag15/bitacora-ia.md)

