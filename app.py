from flask import Flask, render_template, request, jsonify
from bazilio import ejecutar, a_lilypond, ErrorBazilio

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/analizar", methods=["POST"])
def analizar():
    data = request.get_json(silent=True) or {}
    codigo = data.get("notas", "")
    try:
        estado = ejecutar(codigo)
        eventos_ordenados = []
        for num_canal, canal in sorted(estado["canales"].items()):
            for ev in sorted(canal["eventos"], key=lambda e: e["inicio"]):
                eventos_ordenados.append({
                    "canal": num_canal,
                    "clave": canal["clave"],
                    "nota": ev["nota"],
                    "inicio": ev["inicio"],
                    "dur": ev["dur"],
                })

        eventos_ordenados.sort(key=lambda e: (e["inicio"], e["canal"]))
        notas_planas = [e["nota"] for e in eventos_ordenados]

        return jsonify({
            "status": "success",
            "tempo": estado["tempo"],
            "notas": notas_planas,
            "eventos": eventos_ordenados,
            "lilypond": a_lilypond(estado),
        })
    except ErrorBazilio as e:
        return jsonify({
            "status": "error",
            "mensaje": str(e),
        }), 400
    except Exception as e:
        return jsonify({
            "status": "error",
            "mensaje": f"Error interno: {e}",
        }), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)


import glob
import os
import shutil
import subprocess
import tempfile
from flask import jsonify, request, send_file


def _buscar_soundfont():
    rutas_comunes = [
        "/usr/share/sounds/sf2/FluidR3_GM.sf2",
        "/usr/share/sounds/sf2/TimGM6mb.sf2",
        "/usr/share/soundfonts/FluidR3_GM.sf2",
        "/usr/share/soundfonts/default.sf2",
    ]
    for ruta in rutas_comunes:
        if os.path.isfile(ruta):
            return ruta
    encontrados = glob.glob("/usr/share/sounds/**/*.sf2", recursive=True) + glob.glob(
        "/usr/share/soundfonts/**/*.sf2", recursive=True
    )
    return encontrados[0] if encontrados else None


def _extraer_lilypond_y_midi(codigo_bzl):
    if not codigo_bzl or not codigo_bzl.strip():
        raise ValueError("El código Bazilio está vacío.")

    # Reutiliza las funciones existentes del proyecto si están disponibles en el módulo
    if "compilar_bazilio" in globals():
        res = globals()["compilar_bazilio"](codigo_bzl)
        if isinstance(res, dict):
            ly = res.get("lilypond") or res.get("ly") or ""
            midi_bytes = res.get("midi_bytes") or res.get("midi")
            if ly:
                return ly, midi_bytes

    # Respaldo directo si se invoca como script independiente
    lineas = [l.strip() for l in codigo_bzl.splitlines() if l.strip() and not l.strip().startswith("#")]
    tempo = 110
    canal_actual = 1
    canales = {1: {"clave": "sol", "instrumento": "piano", "eventos": []}}

    for linea in lineas:
        if linea.lower().startswith("tempo "):
            try:
                tempo = int(linea.split()[1])
            except (IndexError, ValueError):
                pass
        elif linea.lower().startswith("canal "):
            try:
                canal_actual = int(linea.split()[1])
                canales.setdefault(
                    canal_actual,
                    {
                        "clave": "fa" if canal_actual == 2 else "sol",
                        "instrumento": "bajo" if canal_actual == 2 else "piano",
                        "eventos": [],
                    },
                )
            except (IndexError, ValueError):
                pass
        elif linea.lower().startswith("clave "):
            val = linea.split('"')[1].lower() if '"' in linea else linea.split()[1].lower()
            canales[canal_actual]["clave"] = val
        elif linea.lower().startswith("instrumento "):
            val = linea.split('"')[1].lower() if '"' in linea else linea.split()[1].lower()
            canales[canal_actual]["instrumento"] = val
        else:
            for tok in linea.split():
                if tok.lower() in ("silencio", "r4"):
                    canales[canal_actual]["eventos"].append(("rest", None))
                else:
                    canales[canal_actual]["eventos"].append(("note", tok))

    mapa_ly = {
        "C": "c", "C#": "cis", "DB": "des",
        "D": "d", "D#": "dis", "EB": "ees",
        "E": "e",
        "F": "f", "F#": "fis", "GB": "ges",
        "G": "g", "G#": "gis", "AB": "aes",
        "A": "a", "A#": "ais", "BB": "bes",
        "B": "b",
    }

    def a_ly(nota_str):
        import re
        m = re.match(r"^([A-Ga-g][#b]?)(-?\d+)$", nota_str.strip())
        if not m:
            return "c'4"
        pitch = m.group(1).upper()
        oct_v = int(m.group(2))
        base = mapa_ly.get(pitch, "c")
        diff = oct_v - 3
        if diff > 0:
            return base + ("'" * diff) + "4"
        if diff < 0:
            return base + ("," * abs(diff)) + "4"
        return base + "4"

    nums = sorted(canales.keys())
    wrapper = "\\new PianoStaff <<" if len(nums) == 2 else "\\new StaffGroup <<"
    bloques = []
    for n in nums:
        ch = canales[n]
        clef_cmd = "\\clef bass" if ch["clave"] == "fa" else "\\clef treble"
        inst_midi = "acoustic bass" if "bajo" in ch["instrumento"] else "acoustic grand"
        cuerpo = " ".join("r4" if kind == "rest" else a_ly(val) for kind, val in ch["eventos"]) or "r4"
        bloques.append(
            f'    \\new Staff = "canal{n}" {{\n'
            f'      {clef_cmd}\n'
            f'      \\set Staff.midiInstrument = #"{inst_midi}"\n'
            f'      \\absolute {{\n'
            f'        {cuerpo}\n'
            f'      }}\n'
            f'    }}'
        )

    ly_texto = (
        '\\version "2.24.0"\n'
        "\\score {\n"
        f"  {wrapper}\n"
        + "\n".join(bloques)
        + "\n  >>\n"
        "  \\layout { }\n"
        f"  \\midi {{ \\tempo 4 = {tempo} }}\n"
        "}\n"
    )
    return ly_texto, None


@app.route("/api/partitura-svg", methods=["POST"])
def api_partitura_svg():
    if shutil.which("lilypond") is None:
        return jsonify({"ok": False, "motivo": "lilypond no instalado en este entorno"}), 503

    data = request.get_json(silent=True) or {}
    codigo = data.get("codigo", "")

    try:
        ly_code, _ = _extraer_lilypond_y_midi(codigo)
    except ValueError as exc:
        return jsonify({"ok": False, "motivo": str(exc)}), 400

    with tempfile.TemporaryDirectory() as tmpdir:
        ly_path = os.path.join(tmpdir, "pieza.ly")
        with open(ly_path, "w", encoding="utf-8") as f:
            f.write(ly_code)

        proc = subprocess.run(
            ["lilypond", "-dbackend=svg", "--output", os.path.join(tmpdir, "pieza"), ly_path],
            capture_output=True,
            text=True,
            timeout=25,
        )
        svg_path = os.path.join(tmpdir, "pieza.svg")
        if proc.returncode != 0 or not os.path.isfile(svg_path):
            return jsonify({"ok": False, "motivo": "Error al compilar SVG en LilyPond"}), 500

        with open(svg_path, "r", encoding="utf-8") as f:
            svg_content = f.read()

    return jsonify({"ok": True, "svg": svg_content, "lilypond": ly_code})


@app.route("/api/audio-wav", methods=["POST"])
def api_audio_wav():
    sf2 = _buscar_soundfont()
    if shutil.which("lilypond") is None or shutil.which("fluidsynth") is None or not sf2:
        return jsonify({"ok": False, "motivo": "lilypond, fluidsynth o soundfont no disponibles"}), 503

    data = request.get_json(silent=True) or {}
    codigo = data.get("codigo", "")

    try:
        ly_code, midi_bytes = _extraer_lilypond_y_midi(codigo)
    except ValueError as exc:
        return jsonify({"ok": False, "motivo": str(exc)}), 400

    tmpdir = tempfile.mkdtemp(prefix="bazilio_audio_")
    try:
        mid_path = os.path.join(tmpdir, "pieza.mid")
        wav_path = os.path.join(tmpdir, "pieza.wav")

        if midi_bytes:
            with open(mid_path, "wb") as f:
                f.write(midi_bytes)
        else:
            ly_path = os.path.join(tmpdir, "pieza.ly")
            with open(ly_path, "w", encoding="utf-8") as f:
                f.write(ly_code)
            p_ly = subprocess.run(
                ["lilypond", "--output", os.path.join(tmpdir, "pieza"), ly_path],
                capture_output=True,
                text=True,
                timeout=25,
            )
            candidatos = [
                os.path.join(tmpdir, "pieza.mid"),
                os.path.join(tmpdir, "pieza.midi"),
            ]
            encontrado_mid = next((c for c in candidatos if os.path.isfile(c)), None)
            if p_ly.returncode != 0 or not encontrado_mid:
                return jsonify({"ok": False, "motivo": "No se pudo generar MIDI desde LilyPond"}), 500
            mid_path = encontrado_mid

        p_fs = subprocess.run(
            ["fluidsynth", "-ni", "-F", wav_path, "-r", "44100", sf2, mid_path],
            capture_output=True,
            text=True,
            timeout=25,
        )
        if p_fs.returncode != 0 or not os.path.isfile(wav_path):
            return jsonify({"ok": False, "motivo": "Error al renderizar WAV con FluidSynth"}), 500

        return send_file(wav_path, mimetype="audio/wav", as_attachment=False, download_name="pieza.wav")
    except Exception as exc:
        shutil.rmtree(tmpdir, ignore_errors=True)
        return jsonify({"ok": False, "motivo": str(exc)}), 500
