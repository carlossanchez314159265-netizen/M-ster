# Seguridad marítima

Apuntes y material de la asignatura (máster). Trata la seguridad del buque y la investigación de accidentes marítimos.

## Apuntes

| Tema | Contenido | Archivo | Páginas |
| --- | --- | --- | --- |
| 1 | Principios de seguridad industrial y marítima | [T01 - Principios de seguridad.pdf](<apuntes/T01 - Principios de seguridad.pdf>) | 50 |
| 2 | Seguridad del buque: OMI, UE, sociedades de clasificación y Administración | [IASB_2026_tema_2.pdf](apuntes/IASB_2026_tema_2.pdf) | 19 |
| 3 | Seguridad del diseño y las operaciones | [IASB_2026_tema_3.pdf](apuntes/IASB_2026_tema_3.pdf) | 17 |
| 4 | Principios de investigación de accidentes marítimos | [IASB_2026_tema_4_ppios-iam.pdf](apuntes/IASB_2026_tema_4_ppios-iam.pdf) | 12 |
| 5 | Estudio del factor humano | [Estudio del factor humano.pdf](<apuntes/Estudio del factor humano.pdf>) | 25 |
| 6 | Metodologías de análisis | [Tema 6 Analisis.pdf](<apuntes/Tema 6 Analisis.pdf>) | 29 |
| 7 | Informes y recomendaciones de seguridad | [Tema 7 Informes y rs.pdf](<apuntes/Tema 7 Informes y rs.pdf>) | 11 |

## Material de estudio

El examen es de preguntas cortas. Está en `Estudio/Seguridad maritima/`:

- [GUIA_CONCEPTOS.md](<Estudio/Seguridad maritima/GUIA_CONCEPTOS.md>): conceptos que se confunden, esquemas, listas, caso práctico y dudas de los apuntes.
- [preguntas_cortas.html](<Estudio/Seguridad maritima/preguntas_cortas.html>): entrenador interactivo; descárgalo y ábrelo en el navegador. Guarda el progreso.
- [PREGUNTAS_CORTAS.md](<Estudio/Seguridad maritima/PREGUNTAS_CORTAS.md>): las mismas 106 preguntas con respuesta, para leer o imprimir.

Las preguntas se editan en `preguntas_cortas.txt` y se regeneran con:

```bash
python3 herramientas/generar_cortas.py "Estudio/Seguridad maritima/preguntas_cortas.txt" --clave seg_maritima_cortas --html "Estudio/Seguridad maritima/preguntas_cortas.html" --md "Estudio/Seguridad maritima/PREGUNTAS_CORTAS.md"
```
