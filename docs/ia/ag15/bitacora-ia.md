# Bitácora de uso de IA · AG-15 / HU-RC-21

## Propósito y alcance

Esta bitácora registra el apoyo de IA usado para preparar los entregables E1–E5 de AG-15 en el repositorio `rutacolca-asistente-soporte`. Resume las solicitudes hechas en esta conversación, los cambios asistidos, las decisiones documentadas y las verificaciones disponibles. No atribuye a la IA una revisión independiente del grupo ni presenta resultados de referencia como ejecuciones propias.

## Registro de interacción

| Etapa | Solicitud o prompt usado | Aporte de la IA | Revisión y decisión registrada |
| --- | --- | --- | --- |
| Planificación | Se pidió analizar AG-15, explicar los entregables, las decisiones pendientes y sugerir un nombre para el repositorio. | Se revisó el paquete de recursos y se recomendó inicialmente un nombre centrado en AG-15. | Al compartirse también AG-16 y el repositorio existente, se reconsideró el nombre para el proyecto RutaColca más amplio. La usuaria proporcionó el repositorio a usar. |
| E1 · Especificación | “Realiza primero la tarea 15, comienza con el entregable 1, hazlo completo y commitea en secciones.” | Se redactó `specs/hu-rc-21/spec.md` con la historia, reglas y seis escenarios de aceptación. | Se conservaron los límites, montos, motivos y redondeo indicados por los recursos. Se registró en un commit propio con el identificador HU-RC-21. |
| E2 · Revisión del PR | “Ahora haz el E2 y súbelo también; comitea según indique la práctica.” | Se creó `docs/ia/ag15/revision-pr.md` con la hoja de revisión del Paso 2, la decisión y la comparación de pruebas. | La decisión documentada fue rechazar el borrador tal como está. Se etiquetaron las salidas de las pruebas del borrador y de las compuertas como referencias incluidas en el paquete docente, no como resultados de la implementación nueva. |
| E3 · Implementación y evidencia | Ante “ahora el siguiente”, se interpretó que correspondía E3 según el orden de entregables. | Se implementó `rutacolca/reembolso.py`, se incorporaron las pruebas y herramientas de calidad del proyecto, y se guardaron las salidas en `docs/ia/ag15/`. El verificador se ajustó para crear su archivo temporal de cobertura dentro del repositorio y funcionar en Windows. | Se ejecutaron los comandos documentados abajo. Se registraron los resultados reales: 15/15 pruebas, cobertura de 91 % y 7/7 compuertas. |
| E4 · Instrucciones del agente | Ante “el siguiente”, se interpretó que correspondía E4. | Se completó el `AGENTS.md` raíz con el orden de lectura, TDD, compuerta obligatoria y reglas de seguridad y calidad. | El contenido se basó en la plantilla del alumno y el archivo de referencia del paquete AG-15. Se registró en un commit separado. |
| E5 · Bitácora | “Ahora el E5.” | Se redactó este registro con el historial visible de solicitudes, cambios y verificaciones. | Se limita a lo ocurrido en esta conversación y a los recursos consultados. El grupo debe añadir cualquier prompt o trabajo colaborativo realizado fuera de este registro antes de entregar. |

## Criterios técnicos aplicados

- La especificación de HU-RC-21 se usó como fuente de comportamiento; las pruebas incluidas con el borrador de IA no sustituyeron los criterios de aceptación.
- El cálculo monetario usa `Decimal` y redondeo de mitad hacia arriba. El umbral y los motivos se leen de `rutacolca/politica.py`.
- La función de cálculo no envía correos ni ejecuta comandos externos.
- Se mantuvieron los tests y herramientas de calidad del paquete para que la evaluación sea repetible.

## Verificaciones realizadas

Comando de pruebas ejecutado desde la raíz del repositorio:

```text
python -m pytest -q tests
```

Resultado guardado en `docs/ia/ag15/salida-pytest.txt`:

```text
15 passed
```

Comando de compuertas ejecutado desde la raíz del repositorio:

```text
python calidad/verificar.py rutacolca.reembolso
```

Resultado guardado en `docs/ia/ag15/salida-verificar.txt`:

```text
Resultado: 7/7 compuertas
```

La compuerta informó 91 % de cobertura, sin avisos de Ruff, sin hallazgos medios o altos de Bandit, complejidad máxima 6, dependencias aprobadas y uso de `politica.LIMITE_AGENTE`.

## Decisiones de integración

Cada entregable E1–E4 quedó en un commit separado con el identificador HU-RC-21 y se subió a `main`:

- E1: `0e092f4` · `HU-RC-21: completa especificación de reembolsos`.
- E2: `22918b5` · `HU-RC-21: documenta revision del PR de IA`.
- E3: `bcb6689` · `HU-RC-21: implementa cálculo de reembolsos`.
- E4: `2175ab1` · `HU-RC-21: completa instrucciones de agentes`.

La evaluación del borrador del PR y sus tres pruebas se describe usando las salidas de referencia del docente. Las cifras de 15 pruebas aprobadas y 7/7 compuertas corresponden a la implementación de E3 ejecutada en este repositorio.
