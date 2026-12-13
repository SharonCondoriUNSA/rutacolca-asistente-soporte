# AGENTS.md · RutaColca

## Proyecto

Plataforma de reservas de tours al valle del Colca. Python 3.12. El paquete de la aplicación es `rutacolca/`. Las reglas de negocio compartidas viven en `rutacolca/politica.py`; úsalas como fuente única.

## Cómo trabajar

1. Antes de modificar código, lee `specs/<historia>/spec.md` y confirma qué reglas y criterios de aceptación aplican.
2. Si ya existe una prueba del PR de IA, compárala con la especificación. Las pruebas generadas por IA no reemplazan los criterios de aceptación.
3. Escribe o actualiza primero las pruebas en `tests/`; después implementa el cambio mínimo que las haga pasar.
4. Para cálculos de negocio, consulta las constantes compartidas de `rutacolca/politica.py` en vez de duplicarlas.
5. Ejecuta la compuerta de calidad correspondiente antes de proponer el cambio y registra su salida real.
6. Haz un commit por tarea e incluye el identificador de historia en el mensaje, por ejemplo: `HU-RC-21: describe el cambio`.

## Compuertas obligatorias

Desde la raíz del repositorio, ejecuta:

```bash
python calidad/verificar.py rutacolca.reembolso
```

El resultado debe ser **7/7 compuertas**. No propongas la implementación si falla alguna compuerta; corrige el problema y vuelve a ejecutar el comando.

## Prohibido

- Agregar dependencias que no figuren en `calidad/dependencias_aprobadas.txt`.
- Usar `shell=True`, `eval` o `exec`, o provocar efectos externos como correo o acceso a red desde funciones de cálculo.
- Duplicar límites o motivos que ya estén definidos en `rutacolca/politica.py`.
- Usar `float` para dinero. Usa `Decimal` y el modo de redondeo que indique la especificación.
- Usar como criterio de aceptación una prueba de IA que contradiga la especificación.
- Incluir datos personales reales, credenciales, claves o tokens en el código, las pruebas o los prompts.
