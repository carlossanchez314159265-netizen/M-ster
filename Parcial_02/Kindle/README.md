# Apuntes del parcial 2 para Kindle

Las mismas notas que los PDF de `Parcial_02`, adaptadas a una pantalla pequeña: letra ajustable, índice navegable y las tablas convertidas en listas. Los PDF originales siguen igual en `Parcial_02`.

| Archivo | Qué es |
|---|---|
| `0_Militar_Supervivencia_y_Modularidad.epub` | **Lo que entra de militar**: Supervivencia y Modularidad, con preguntas de desarrollo respondidas |
| `1_Militar_al_grano.epub` | Parte militar, lo mínimo (versión de 4 páginas) |
| `2_Civil_14_preguntas.epub` | Las 14 preguntas de la parte civil |
| `3_Militar_completo.epub` | Parte militar completa, para consultar |
| `*_kindle.pdf` | Lo mismo en PDF de tamaño de página de Kindle (9 x 12 cm) |

## Cómo pasarlos al Kindle

- **Recomendado: EPUB con «Enviar a Kindle».** Por la web de Amazon (*Send to Kindle*), la app *Send to Kindle* del móvil u ordenador, o un correo a tu dirección `@kindle.com` (Amazon > Contenido y dispositivos > Preferencias > Configuración de documentos personales). Amazon convierte el EPUB y se lee como un libro: puedes cambiar el tamaño de letra y saltar por el índice.
- **Por cable USB:** copia los `*_kindle.pdf` a la carpeta `documents` del Kindle. Por cable no se pueden pasar EPUB.

## Regenerarlos

Si cambian los `.html` de `Parcial_02`:

```bash
python3 Parcial_02/Kindle/generar_kindle.py
```
