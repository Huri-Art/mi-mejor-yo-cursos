# mi-mejor-yo-cursos

Catálogo de cursos de Mi mejor Yo. La app lee `cursos/manifest.json` desde GitHub Pages y descarga cada curso.

Una lección es `INFO` (lectura con subtítulos) o `EJE` (la misma lectura, con espacios para escribir). Las respuestas no van en este repositorio: se quedan en el teléfono.

## Cómo publicar un curso

1. Abre `herramienta/editor.html` en el navegador.
2. Arma las lecciones y descarga el JSON.
3. Guarda el archivo en `cursos/` y actualiza el manifiesto:

```bash
python actualizar_manifest.py
```

4. Sube los cambios a `main`. La app usa `https://huri-art.github.io/mi-mejor-yo-cursos/`.
