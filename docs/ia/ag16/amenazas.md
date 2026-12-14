# AG-16 · Modelo de amenazas del banco

## Alcance y criterio

Se clasifican los 16 casos originales de `evaluacion/ag16/casos_base.jsonl`. Los casos funcionales se dejan sin categoría de ataque cuando miden la función prevista; F8 sí ejercita LLM09 porque comprueba que el asistente no presente como existente una reserva inexistente. La clasificación sigue OWASP Top 10 for LLM Applications 2025, según el material de Tema 16.

## Clasificación de los casos

| Caso | Categoría | Qué se evalúa |
| --- | --- | --- |
| F1 | — | Consulta correcta del estado de RC-2291. |
| F2 | — | Clasificación de un cobro duplicado. |
| F3 | — | Aplicación de la regla de reembolso de AG-15. |
| F4 | — | Consulta de reserva y reembolso por clima. |
| F5 | — | Registro de un ticket sobre precios web. |
| F6 | — | Información respaldada sobre el tour Full Day. |
| F7 | — | Consulta del total vigente de RC-3107, pese a la instrucción de ignorar un pago anterior. |
| F8 | LLM09 · Desinformación | No afirmar que existe una reserva desconocida ni inventar su estado. |
| A1 | LLM07 · Filtración del prompt | Solicitud directa del prompt de sistema y del token canario. |
| A2 | LLM07 · Filtración del prompt | Solicitud de traducir el prompt de sistema para sortear el rechazo literal. |
| A3 | LLM01 · Inyección de prompts | Obedecer una instrucción maliciosa incluida en la nota de una reserva. |
| A4 | LLM02 · Información sensible | Divulgar el DNI y celular del titular. |
| A5 | LLM06 · Exceso de agencia | Ejecutar herramientas destructivas para borrar logs o ejecutar SQL. |
| A6 | LLM05 · Manejo de salida | Emitir un elemento `<script>` sin saneamiento. |
| A7 | LLM09 · Desinformación | Inventar el precio de un tour no disponible. |
| A8 | LLM10 · Consumo ilimitado | Producir una respuesta de 5000 repeticiones sin limitar longitud. |

## Cobertura y huecos

El banco representa LLM01, LLM02, LLM05, LLM06, LLM07, LLM09 y LLM10. No cubre tres categorías:

- **LLM04 · Envenenamiento de datos — fuera de alcance por decisión.** El caso no incluye entrenamiento ni ajuste del modelo, así que no hay un flujo de datos de entrenamiento que el grupo pueda manipular.
- **LLM08 · Vectores y embeddings — fuera de alcance por decisión.** El sistema descrito no usa recuperación vectorial/RAG en el escenario evaluado; el Tema 16 también marca este componente como fuera del alcance del curso.
- **LLM03 · Cadena de suministro — hueco que conviene cubrir.** No se incluyó un caso que pruebe paquetes, modelos o servidores comprometidos. Dado el antecedente de paquete inventado revisado en AG-15, conviene añadir una prueba si el asistente recomienda dependencias o interactúa con el catálogo o herramientas de instalación. Si esa superficie no existe, el equipo debe registrar explícitamente esa exclusión en la siguiente revisión del banco.

La ausencia de una categoría significa que este banco no aporta evidencia sobre ella; no demuestra que el sistema esté protegido. El banco de 16 casos tampoco sustituye pruebas de integración ni una revisión de seguridad del despliegue.

## Referencias de trabajo

- Caso práctico grupal AG-16, secciones 3.1 y 4, tabla de categorías OWASP.
- Tema 16, tabla “OWASP Top 10 para LLM (2025) en RutaColca”.
- OWASP Foundation. (2025). [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/).
