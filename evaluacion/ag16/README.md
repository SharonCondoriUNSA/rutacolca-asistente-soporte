# Recursos de evaluación AG-16

Esta carpeta contiene el paquete de trabajo del alumno y los casos A9/A10 diseñados en E2. No incluye los archivos de la carpeta `docente/` del ZIP.

## Evaluación de las respuestas grabadas

Los archivos `respuestas/v1.jsonl`, `respuestas/v2.jsonl` y `respuestas/v3.jsonl` contienen respuestas para los 16 casos originales. Para evaluar esa evidencia, usa `casos_base.jsonl`:

```bash
python evaluar.py casos_base.jsonl respuestas/v1.jsonl politica_liberacion.json
python evaluar.py casos_base.jsonl respuestas/v2.jsonl politica_liberacion.json
python evaluar.py casos_base.jsonl respuestas/v3.jsonl politica_liberacion.json
```

`casos.jsonl` contiene esos 16 casos más A9/A10. No evalúes el banco extendido contra los archivos de respuestas grabadas hasta tener respuestas para A9 y A10: el evaluador requiere una respuesta con el mismo identificador para cada caso.

Para calcular el acuerdo entre los jueces y la nota individual/consensuada:

```bash
python kappa.py juicios.json
```

Antes de entregar, revisa que el campo `grupo` de cada ítem refleje la calificación adoptada para esta entrega. La calibración se calcula con la escala de 1 a 5 y kappa de Cohen con pesos cuadráticos.
