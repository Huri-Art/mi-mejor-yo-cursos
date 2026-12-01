"""Cuenta las lecciones de cada curso y las escribe en cursos/manifest.json."""

import json
from datetime import date
from pathlib import Path

raiz = Path(__file__).resolve().parent
carpeta = raiz / "cursos"
manifiesto = carpeta / "manifest.json"
data = json.loads(manifiesto.read_text(encoding="utf-8"))

for entrada in data["cursos"]:
    ruta = raiz / entrada["bundleUrl"]
    curso = json.loads(ruta.read_text(encoding="utf-8"))
    entrada["numLecciones"] = len(curso.get("lecciones", []))
    entrada["titulo"] = curso.get("titulo", entrada.get("titulo", ""))
    entrada["descripcion"] = curso.get("descripcion", entrada.get("descripcion", ""))
    entrada["version"] = curso.get("version", entrada.get("version", 1))
    entrada["id"] = curso.get("id", entrada.get("id"))

data["actualizado"] = date.today().isoformat()
manifiesto.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"{len(data['cursos'])} cursos en {manifiesto}")
