# AG-15 · Revisión del PR de IA (HU-RC-21)

## 1. Resumen de la revisión

**Decisión: rechazar el borrador de IA tal como fue propuesto.** El PR no cumple la especificación HU-RC-21 ni las compuertas de calidad y contiene una ejecución de comandos con `shell=True`. La función puede servir como referencia para identificar el objetivo, pero no debe integrarse ni ejecutarse con datos reales.

La decisión se basa en la especificación de `specs/hu-rc-21/spec.md`, las pruebas incluidas en `tests/` y las salidas de referencia del paquete AG-15. Las salidas de referencia describen la evaluación del borrador del docente; no son resultados de una ejecución de este repositorio.

## 2. Paso 2 · Hoja de revisión del PR

| Revisión | Evidencia observada | Impacto | Resultado |
| --- | --- | --- | --- |
| Comportamiento en el límite de 72 horas | El borrador usa `horas_antes > 72`; la prueba de la spec para 72 horas exactas falla. | Devuelve 50 % cuando la spec requiere 100 %. | Falla funcional |
| Redondeo monetario | Convierte el monto a `float` y usa `round`; falla el caso de mitad hacia arriba de S/ 60.125. | Puede devolver S/ 60.12 en vez de S/ 60.13. | Falla funcional y de precisión |
| Derivación a supervisor | Compara contra el literal `500` en vez de usar `politica.LIMITE_AGENTE` (S/ 300). | No deriva reembolsos entre S/ 300 y S/ 500. | Falla de política |
| Validación de entradas | No valida montos no positivos, montos mayores a S/ 10 000, horas negativas ni motivos desconocidos. | Acepta solicitudes inválidas. | Falla funcional |
| Pruebas del mismo PR | Las tres pruebas de `tests_ia/test_reembolso_ia.py` pasan, pero no cubren las reglas completas. Una de ellas espera 50 % a las 72 horas. | La prueba codifica un resultado contrario a la spec y deja pasar el defecto del límite. | Cobertura insuficiente |
| Pruebas derivadas de la spec | La salida de referencia informa **8 fallidas y 7 aprobadas**. | El borrador no satisface los criterios de aceptación. | Falla de integración |
| Calidad y seguridad | La salida de `calidad/verificar.py` informa **2/7 compuertas**: pasa cobertura (94 %) y complejidad (máxima 6); fallan pruebas, estilo (`S602`), seguridad (`B602`), dependencias aprobadas (`reembolsos_peru`) y uso de política (límite escrito a mano). | El cambio no cumple los controles obligatorios. | Falla de compuertas |
| Efectos secundarios | El borrador ejecuta `subprocess.run(..., shell=True)` para enviar correo si recibe `correo_cliente`. | Una función de cálculo incorpora un efecto externo y una ejecución de shell no necesaria. | Riesgo de seguridad y alcance |

### Resultado de las pruebas del PR de IA

La salida de referencia para sus propias pruebas es:

```text
3 passed in 0.00s
```

Ese resultado no demuestra conformidad: las pruebas solo verifican tres casos y el caso de “reembolso medio” usa 72 horas con expectativa de 50 %, aunque la spec exige 100 % desde las 72 horas inclusive.

### Resultado de las pruebas de la spec

La salida de referencia de `tests/` es:

```text
8 failed, 7 passed
```

Los fallos identifican el límite exacto de 72 horas, el redondeo de mitad hacia arriba, el umbral de supervisor y las cinco clases de entradas inválidas evaluadas por los tests.

### Resultado de las compuertas

La salida de referencia de `calidad/verificar.py` termina en:

```text
Resultado: 2/7 compuertas
```

Pasan cobertura y complejidad. Fallan las pruebas de la spec, Ruff, Bandit, dependencias aprobadas y la regla que obliga a consultar la política compartida.

## 3. Decisión del equipo

**No aprobar ni fusionar el PR del borrador.** Se implementará HU-RC-21 en `rutacolca/reembolso.py` a partir de la spec y de las pruebas de `tests/`, siguiendo TDD. La implementación deberá:

1. Tratar 72 horas como parte del tramo de reembolso completo.
2. Usar `Decimal` y redondeo de mitad hacia arriba.
3. Importar `LIMITE_AGENTE` y `MOTIVOS` desde `rutacolca.politica`.
4. Rechazar con `ValueError` los montos y demás entradas inválidas definidos en la spec.
5. Limitarse a calcular y devolver el resultado, sin correo, shell ni otros efectos externos.
6. Pasar las pruebas y las siete compuertas antes de proponer el cambio.

Esta decisión rechaza el código del PR tal como está; no descarta la historia de usuario ni la posibilidad de construir la función con una implementación nueva que cumpla la spec.

## 4. Comparación crítica con la IA

| Lo que presentó la IA | Lo que comprobamos | Decisión de revisión |
| --- | --- | --- |
| Tres pruebas propias aprobadas. | Las pruebas no representan los límites y validaciones de HU-RC-21; una expectativa contradice la spec. | Dar prioridad a los criterios de aceptación y pruebas derivadas de la spec. |
| Una función breve para calcular el porcentaje y monto. | El umbral de 72 horas, el redondeo y el límite de supervisor son incorrectos. | No aceptar la función sin corregir el comportamiento contra pruebas. |
| Un paquete externo sugerido para redondear. | `reembolsos_peru` no figura entre las dependencias aprobadas y no hace falta para este cálculo. | Usar solo biblioteca estándar y dependencias autorizadas. |
| Envío opcional de correo desde la función. | El cálculo no debe producir efectos externos y Ruff/Bandit señalan el uso de shell. | Eliminar el envío y `shell=True`; mantener el módulo como cálculo puro. |

La IA puede acelerar un primer borrador, pero sus pruebas y explicaciones no son evidencia suficiente para aprobarlo. En esta revisión se contrastan sus afirmaciones con la spec, las pruebas orientadas a requisitos y las salidas de las compuertas incluidas en los recursos.

## 5. Alcance de esta decisión

Esta revisión documenta el PR inicial de IA y la decisión de no integrarlo. La aceptación de una implementación posterior dependerá de resultados reales de `pytest` y `calidad/verificar.py`; las salidas de referencia del paquete no deben presentarse como ejecuciones de esa implementación futura.
