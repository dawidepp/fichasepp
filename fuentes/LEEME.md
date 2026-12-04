# Fuentes (material de trabajo, no para alumnos)

- `fichas/fichas.html`: programa de fichas completo (todas las clases). `fichas/c1/`: audios de palabras y ejemplos de la clase 1.
- `fichas/alumnos/alumnos.json`: qué clases tiene cada alumno.
- Actualizar las apps (desde la raíz del repo): `python3 fuentes/fichas/alumnos/build.py && python3 fuentes/fichas/web/build_web.py`, después commit y push.
- `clases/`: original del PDF del alumno (`clase1-alumno-fuente.html`) y `render-pdf.js` para generar el PDF. La página de audios de la clase 1 es directamente `/clase1/index.html` (con `palabras/pNN.mp3` para el PDF).
- `audios-originales/`: los mp3 tal como salen de ElevenLabs, antes de cortarlos.
