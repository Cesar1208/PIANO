# Documentacion — Actividad 2: Varios canales y clave de Fa

## Resumen
- Backend y logica implementados en Python (`bazilio/lenguaje.py`, `bazilio/musica.py`, `app.py`).
- Soporte para multiples canales (`1..8`), clave de Sol (`"sol"`) y clave de Fa (`"fa"`), silencios (`silencio` / `r4`), `PianoStaff` para 2 canales y `StaffGroup` en otros casos.
- Exportacion a `.ly` y `.mid` multipista con asignacion de instrumento por canal.
- Interfaz web con piano interactivo, reproduccion en navegador, vista de partitura y descarga `.bzl`.

## Pieza a dos manos (16 tiempos por mano)
- Canal 1 (clave de Sol): 16 tiempos.
- Canal 2 (clave de Fa, instrumento bajo): 16 tiempos (8 notas + 8 silencios).

## Que fue lo mas dificil y como se resolvio
Lo mas complejo fue mantener el tiempo independiente por canal, insertar silencios `r4` entre notas de distinta posicion temporal y seleccionar `PianoStaff` frente a `StaffGroup` segun el numero de canales activos. Se resolvio estructurando cada canal con su propio estado (`tiempo`, `clave`, `instrumento`, `eventos`) y validandolo con `pytest`.
