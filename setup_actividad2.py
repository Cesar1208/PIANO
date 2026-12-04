import os
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))


def write_file(rel_path: str, content: str):
    full_path = os.path.join(ROOT, rel_path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content.lstrip("\n"))
    print(f"[OK] Creado: {rel_path}")


MUSIC_G4 = """
grammar Music;

prog
    : instruccion+ EOF
    ;

instruccion
    : CANAL expr          # Canal
    | CLAVE TEXTO         # Clave
    | SILENCIO            # Silencio
    | TEMPO INT           # Tempo
    | INSTRUMENTO TEXTO   # InstrumentoTexto
    | INSTRUMENTO INT     # InstrumentoNumero
    | notaExpr+           # NotasLinea
    ;

notaExpr
    : NOTA              # NoteExpr
    ;

expr
    : INT               # IntExpr
    | '(' expr ')'      # ParensExpr
    ;

CANAL       : 'canal' ;
CLAVE       : 'clave' ;
SILENCIO    : 'silencio' ;
TEMPO       : 'tempo' ;
INSTRUMENTO : 'instrumento' ;

NOTA
    : [A-Ga-g] ('#' | 'b')? [0-8]
    ;

TEXTO
    : '"' (~["\\r\\n])* '"'
    ;

INT
    : [0-9]+
    ;

COMENTARIO_LINEA
    : '//' ~[\\r\\n]* -> skip
    ;

COMENTARIO_BLOQUE
    : '###' .*? '###' -> skip
    ;

WS
    : [ \\t\\r\\n]+ -> skip
    ;
"""

BAZILIO_INIT = """
from .lenguaje import ejecutar, ErrorBazilio, MAX_CANALES
from .musica import a_lilypond, a_midi, NOMBRE_LILYPOND

__all__ = [
    "ejecutar",
    "ErrorBazilio",
    "MAX_CANALES",
    "a_lilypond",
    "a_midi",
    "NOMBRE_LILYPOND",
]
"""

BAZILIO_LENGUAJE = """
import re
from antlr4 import InputStream, CommonTokenStream

MAX_CANALES = 8

try:
    from MusicLexer import MusicLexer
    from MusicParser import MusicParser
    from MusicVisitor import MusicVisitor
    _HAS_ANTLR_GEN = True
except Exception:
    _HAS_ANTLR_GEN = False


class ErrorBazilio(Exception):
    pass


def _parsear_con_python_puro(codigo: str):
    limpio = re.sub(r"###.*?###", " ", codigo, flags=re.DOTALL)
    limpio = re.sub(r"//[^\\r\\n]*", " ", limpio)

    instrucciones = []
    for raw_line in limpio.splitlines():
        line = raw_line.strip()
        if not line:
            continue

        m_canal = re.match(r"^canal\\s+(.+)$", line, flags=re.IGNORECASE)
        if m_canal:
            expr_str = m_canal.group(1).strip()
            m_paren = re.fullmatch(r"\\(\\s*([0-9]+)\\s*\\)", expr_str)
            if m_paren:
                val = int(m_paren.group(1))
            elif re.fullmatch(r"[0-9]+", expr_str):
                val = int(expr_str)
            else:
                raise ErrorBazilio("Se esperaba un numero entero en canal.")
            instrucciones.append(("canal", val))
            continue

        m_clave = re.match(r'^clave\\s+"([^"\\r\\n]*)"$', line, flags=re.IGNORECASE)
        if m_clave:
            instrucciones.append(("clave", m_clave.group(1)))
            continue

        if re.fullmatch(r"silencio", line, flags=re.IGNORECASE):
            instrucciones.append(("silencio", None))
            continue

        m_tempo = re.match(r"^tempo\\s+([0-9]+)$", line, flags=re.IGNORECASE)
        if m_tempo:
            instrucciones.append(("tempo", int(m_tempo.group(1))))
            continue

        m_inst_txt = re.match(r'^instrumento\\s+"([^"\\r\\n]*)"$', line, flags=re.IGNORECASE)
        if m_inst_txt:
            instrucciones.append(("inst_txt", m_inst_txt.group(1)))
            continue

        m_inst_num = re.match(r"^instrumento\\s+([0-9]+)$", line, flags=re.IGNORECASE)
        if m_inst_num:
            instrucciones.append(("inst_num", int(m_inst_num.group(1))))
            continue

        tokens = line.split()
        notas = []
        for tok in tokens:
            if not re.fullmatch(r"[A-Ga-g][#b]?[0-8]", tok):
                raise ErrorBazilio(f"Error de sintaxis cerca de: {tok}")
            notas.append(tok)
        instrucciones.append(("notas", notas))

    if not instrucciones:
        raise ErrorBazilio("El programa esta vacio.")
    return instrucciones


def _ejecutar_instrucciones(instrucciones):
    canal_actual = 1
    tempo = 120
    canales = {
        i: {
            "clave": "sol",
            "instrumento": 0,
            "tiempo": 0,
            "eventos": [],
        }
        for i in range(1, MAX_CANALES + 1)
    }

    mapa_inst = {
        "piano": 0,
        "acoustic grand": 0,
        "bajo": 32,
        "acoustic bass": 32,
        "violin": 40,
    }

    for kind, payload in instrucciones:
        if kind == "canal":
            if isinstance(payload, bool) or not isinstance(payload, int):
                raise ErrorBazilio("Se esperaba un numero entero.")
            if not 1 <= payload <= MAX_CANALES:
                raise ErrorBazilio(f"El canal debe estar entre 1 y {MAX_CANALES}.")
            canal_actual = payload
        elif kind == "clave":
            clave = payload.strip().lower()
            if clave not in ("sol", "fa"):
                raise ErrorBazilio('La clave debe ser "sol" o "fa".')
            canales[canal_actual]["clave"] = clave
        elif kind == "silencio":
            canales[canal_actual]["tiempo"] += 1
        elif kind == "tempo":
            if not 20 <= payload <= 300:
                raise ErrorBazilio("El tempo debe estar entre 20 y 300.")
            tempo = payload
        elif kind == "inst_txt":
            nombre = payload.strip().lower()
            if nombre not in mapa_inst:
                raise ErrorBazilio(f'Instrumento desconocido: "{nombre}".')
            canales[canal_actual]["instrumento"] = mapa_inst[nombre]
        elif kind == "inst_num":
            if not 0 <= payload <= 127:
                raise ErrorBazilio("El programa MIDI debe estar entre 0 y 127.")
            canales[canal_actual]["instrumento"] = payload
        elif kind == "notas":
            for nota in payload:
                ch = canales[canal_actual]
                inicio = ch["tiempo"]
                dur = 1
                ch["eventos"].append({
                    "nota": nota,
                    "inicio": inicio,
                    "dur": dur,
                })
                ch["tiempo"] = inicio + dur

    return {
        "tempo": tempo,
        "canales": canales,
    }


def ejecutar(codigo: str) -> dict:
    if not codigo or not codigo.strip():
        raise ErrorBazilio("El programa esta vacio.")

    if _HAS_ANTLR_GEN:
        input_stream = InputStream(codigo)
        lexer = MusicLexer(input_stream)
        stream = CommonTokenStream(lexer)
        parser = MusicParser(stream)
        tree = parser.prog()
        if parser.getNumberOfSyntaxErrors() > 0:
            raise ErrorBazilio("Error de sintaxis en el codigo.")

        class Visitor(MusicVisitor):
            def __init__(self):
                self.insts = []

            def visitCanal(self, ctx):
                self.insts.append(("canal", self.visit(ctx.expr())))

            def visitClave(self, ctx):
                txt = ctx.TEXTO().getText()[1:-1]
                self.insts.append(("clave", txt))

            def visitSilencio(self, ctx):
                self.insts.append(("silencio", None))

            def visitTempo(self, ctx):
                self.insts.append(("tempo", int(ctx.INT().getText())))

            def visitInstrumentoTexto(self, ctx):
                txt = ctx.TEXTO().getText()[1:-1]
                self.insts.append(("inst_txt", txt))

            def visitInstrumentoNumero(self, ctx):
                self.insts.append(("inst_num", int(ctx.INT().getText())))

            def visitNotasLinea(self, ctx):
                notas = [n.NOTA().getText() for n in ctx.notaExpr()]
                self.insts.append(("notas", notas))

            def visitIntExpr(self, ctx):
                return int(ctx.INT().getText())

            def visitParensExpr(self, ctx):
                return self.visit(ctx.expr())

        v = Visitor()
        v.visit(tree)
        return _ejecutar_instrucciones(v.insts)

    return _ejecutar_instrucciones(_parsear_con_python_puro(codigo))
"""

BAZILIO_MUSICA = """
NOMBRE_LILYPOND = {
    0: "acoustic grand",
    32: "acoustic bass",
    40: "violin",
}

NOTAS_SEMITONOS = {
    "C": 0,
    "D": 2,
    "E": 4,
    "F": 5,
    "G": 7,
    "A": 9,
    "B": 11,
}


def a_lilypond_nota(nota_str: str) -> str:
    letra = nota_str[0].lower()
    resto = nota_str[1:]
    alteracion = ""
    octava_str = resto

    if "#" in resto:
        alteracion = "is"
        octava_str = resto.replace("#", "")
    elif "b" in resto:
        alteracion = "es"
        octava_str = resto.replace("b", "")

    octava = int(octava_str) if octava_str else 4
    diff = octava - 3
    if diff > 0:
        marca_octava = "'" * diff
    elif diff < 0:
        marca_octava = "," * abs(diff)
    else:
        marca_octava = ""

    return f"{letra}{alteracion}{marca_octava}4"


def _voz(num_canal: int, canal: dict) -> str:
    clef = "treble" if canal["clave"] == "sol" else "bass"
    inst_line = ""
    if canal["instrumento"] in NOMBRE_LILYPOND:
        inst_line = f'    \\\\set Staff.midiInstrument = #"{NOMBRE_LILYPOND[canal["instrumento"]]}"\\n'

    elementos = []
    fin = 0
    for evento in sorted(canal["eventos"], key=lambda e: e["inicio"]):
        if evento["inicio"] > fin:
            elementos.extend(["r4"] * (evento["inicio"] - fin))
        elementos.append(a_lilypond_nota(evento["nota"]))
        fin = evento["inicio"] + evento["dur"]

    cuerpo = " ".join(elementos) if elementos else "r4"
    return (
        f'  \\\\new Staff = "canal{num_canal}" {{\\n'
        f'    \\\\clef {clef}\\n'
        f'{inst_line}'
        f'    \\\\absolute {{\\n'
        f'      {cuerpo}\\n'
        f'    }}\\n'
        f'  }}'
    )


def a_lilypond(estado: dict) -> str:
    canales_activos = [
        (num, datos)
        for num, datos in sorted(estado["canales"].items())
        if datos["eventos"] or datos["tiempo"] > 0
    ]
    if not canales_activos:
        canales_activos = [(1, estado["canales"][1])]

    staves = "\\n".join(_voz(num, datos) for num, datos in canales_activos)
    contenedor = "PianoStaff" if len(canales_activos) == 2 else "StaffGroup"
    tempo = estado.get("tempo", 120)

    return (
        '\\\\version "2.24.0"\\n'
        "\\\\score {\\n"
        f"  \\\\new {contenedor} <<\\n"
        f"{staves}\\n"
        "  >>\\n"
        "  \\\\layout { }\\n"
        f"  \\\\midi {{ \\\\\\\\tempo 4 = {tempo} }}\\n"
        "}\\n"
    )


def _nota_a_midi(nota_str: str) -> int:
    letra = nota_str[0].upper()
    resto = nota_str[1:]
    delta = 0
    octava_str = resto
    if "#" in resto:
        delta = 1
        octava_str = resto.replace("#", "")
    elif "b" in resto:
        delta = -1
        octava_str = resto.replace("b", "")
    octava = int(octava_str) if octava_str else 4
    return (octava + 1) * 12 + NOTAS_SEMITONOS[letra] + delta


def a_midi(estado: dict, ruta_salida: str = "salida.mid") -> str:
    from mido import MidiFile, MidiTrack, Message, MetaMessage, bpm2tempo

    mid = MidiFile(type=1, ticks_per_beat=480)
    tempo_track = MidiTrack()
    mid.tracks.append(tempo_track)
    tempo_track.append(
        MetaMessage("set_tempo", tempo=bpm2tempo(estado.get("tempo", 120)), time=0)
    )

    canales_activos = [
        (num, datos)
        for num, datos in sorted(estado["canales"].items())
        if datos["eventos"]
    ]

    for idx_pista, (_, datos) in enumerate(canales_activos):
        midi_ch = idx_pista % 16
        track = MidiTrack()
        mid.tracks.append(track)
        track.append(
            Message("program_change", program=datos["instrumento"], channel=midi_ch, time=0)
        )

        eventos_abs = []
        for ev in sorted(datos["eventos"], key=lambda e: e["inicio"]):
            tick_inicio = ev["inicio"] * 480
            tick_fin = (ev["inicio"] + ev["dur"]) * 480
            midi_note = _nota_a_midi(ev["nota"])
            eventos_abs.append((tick_inicio, "on", midi_note))
            eventos_abs.append((tick_fin, "off", midi_note))

        eventos_abs.sort(key=lambda x: (x[0], 0 if x[1] == "off" else 1))
        ultimo_tick = 0
        for tick, tipo, nota_midi in eventos_abs:
            delta_ticks = max(0, tick - ultimo_tick)
            if tipo == "on":
                track.append(
                    Message("note_on", note=nota_midi, velocity=80, channel=midi_ch, time=delta_ticks)
                )
            else:
                track.append(
                    Message("note_off", note=nota_midi, velocity=0, channel=midi_ch, time=delta_ticks)
                )
            ultimo_tick = tick

    mid.save(ruta_salida)
    return ruta_salida
"""

APP_PY = """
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
"""

INDEX_HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Bazilio Studio — Piano, Canales y Clave de Fa</title>
  <script src="https://cdn.jsdelivr.net/npm/vexflow@1.2.93/releases/vexflow-min.js"></script>
  <style>
    :root {
      --bg: #0b0f17;
      --card: #131a26;
      --card-2: #1b2434;
      --text: #f1f5f9;
      --muted: #94a3b8;
      --primary: #3b82f6;
      --accent: #10b981;
      --border: #263248;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: 'Inter', 'Segoe UI', system-ui, sans-serif;
      background: radial-gradient(circle at 20% 0%, #1d2b45 0%, var(--bg) 58%);
      color: var(--text);
      min-height: 100vh;
    }
    .wrap { max-width: 1060px; margin: 0 auto; padding: 26px 18px 50px; }
    .top {
      display: flex; justify-content: space-between; align-items: center;
      flex-wrap: wrap; gap: 12px; margin-bottom: 18px;
    }
    .top h1 { margin: 0; font-size: 1.5rem; font-weight: 700; }
    .top p { margin: 3px 0 0; color: var(--muted); font-size: 0.9rem; }
    .card {
      background: var(--card); border: 1px solid var(--border);
      border-radius: 16px; padding: 18px; margin-bottom: 18px;
      box-shadow: 0 12px 30px rgba(0, 0, 0, 0.28);
    }
    textarea {
      width: 100%; min-height: 150px; border-radius: 12px;
      border: 1px solid var(--border); background: var(--card-2);
      color: #e2e8f0; padding: 12px; font-family: 'Fira Code', monospace;
      font-size: 14px; line-height: 1.5; resize: vertical;
    }
    .btns { display: flex; flex-wrap: wrap; gap: 10px; margin-top: 12px; }
    button {
      border: none; border-radius: 10px; padding: 10px 16px;
      font-weight: 600; font-size: 0.92rem; cursor: pointer;
      transition: transform 0.08s ease, filter 0.15s ease;
    }
    button:hover { filter: brightness(1.08); }
    button:active { transform: scale(0.98); }
    .btn-play { background: linear-gradient(135deg, #10b981, #059669); color: #04130c; }
    .btn-main { background: linear-gradient(135deg, #3b82f6, #2563eb); color: #fff; }
    .btn-ghost { background: var(--card-2); color: var(--text); border: 1px solid var(--border); }
    .status {
      margin-top: 12px; padding: 10px 14px; border-radius: 10px;
      background: var(--card-2); color: var(--muted); font-size: 0.9rem;
    }
    .piano-box { overflow-x: auto; padding: 8px 0; }
    .piano {
      position: relative; display: flex; width: 560px; height: 170px;
      margin: 0 auto; user-select: none; background: #090c12;
      padding: 6px 6px 0; border-radius: 12px; border: 1px solid #334155;
    }
    .wkey {
      flex: 1; background: linear-gradient(180deg, #ffffff 0%, #e5e7eb 100%);
      border: 1px solid #1e293b; border-radius: 0 0 8px 8px;
      display: flex; align-items: flex-end; justify-content: center;
      padding-bottom: 10px; color: #0f172a; font-weight: 700; font-size: 0.8rem;
      cursor: pointer; z-index: 1;
    }
    .wkey.active { background: linear-gradient(180deg, #93c5fd 0%, #3b82f6 100%); color: #fff; }
    .bkey {
      position: absolute; top: 6px; width: 34px; height: 104px;
      background: linear-gradient(180deg, #334155 0%, #090d16 100%);
      border: 1px solid #020617; border-radius: 0 0 6px 6px;
      display: flex; align-items: flex-end; justify-content: center;
      padding-bottom: 8px; color: #cbd5e1; font-size: 0.68rem;
      cursor: pointer; z-index: 2;
    }
    .bkey.active { background: linear-gradient(180deg, #34d399 0%, #059669 100%); color: #052e16; }
    .score { background: #fff; color: #111; border-radius: 12px; padding: 14px; overflow-x: auto; min-height: 155px; }
    pre {
      margin: 0; background: var(--card-2); border: 1px solid var(--border);
      border-radius: 12px; padding: 14px; overflow-x: auto; font-size: 12.5px; color: #cbd5e1;
    }
  </style>
</head>
<body>
  <div class="wrap">
    <div class="top">
      <div>
        <h1>Bazilio Studio — Canales y Clave de Fa</h1>
        <p>Intérprete Python + Piano Interactivo + Partitura de Dos Manos</p>
      </div>
      <div>
        <label style="color:var(--muted);font-size:0.88rem;">Octava:</label>
        <select id="octava" style="background:var(--card-2);color:var(--text);border:1px solid var(--border);border-radius:8px;padding:6px 10px;">
          <option value="3">3</option>
          <option value="4" selected>4</option>
          <option value="5">5</option>
        </select>
      </div>
    </div>

    <div class="card">
      <textarea id="cajaNotas">tempo 110

canal 1
clave "sol"
E4 F4 G4 A4 G4 F4 E4 D4 C4 D4 E4 F4 G4 A4 G4 E4

canal 2
clave "fa"
instrumento "bajo"
C3 silencio G2 silencio C3 silencio G2 silencio A2 silencio E2 silencio F2 silencio G2 silencio</textarea>

      <div class="btns">
        <button class="btn-play" onclick="procesarYReproducir()">▶ Reproducir y Dibujar</button>
        <button class="btn-ghost" onclick="insertar('silencio')">+ silencio</button>
        <button class="btn-ghost" onclick="insertar('canal 2\\nclave \"fa\"')">+ canal 2 (Fa)</button>
        <button class="btn-main" onclick="guardarBzl()">Descargar .bzl</button>
        <button class="btn-ghost" onclick="window.print()">Guardar PDF</button>
      </div>
      <div id="status" class="status">Listo para interpretar tu pieza.</div>
    </div>

    <div class="card">
      <div style="font-weight:600;margin-bottom:8px;">Piano interactivo</div>
      <div class="piano-box">
        <div id="piano" class="piano"></div>
      </div>
    </div>

    <div class="card">
      <div style="font-weight:600;margin-bottom:8px;">Pentagrama</div>
      <div class="score"><div id="pentagrama"></div></div>
    </div>

    <div class="card">
      <div style="font-weight:600;margin-bottom:8px;">Código LilyPond (.ly)</div>
      <pre id="lilypondOut"></pre>
    </div>
  </div>

  <script>
    const baseFreq = {
      'C': 261.63, 'C#': 277.18, 'D': 293.66, 'D#': 311.13,
      'E': 329.63, 'F': 349.23, 'F#': 369.99, 'G': 392.00,
      'G#': 415.30, 'A': 440.00, 'A#': 466.16, 'B': 493.88
    };
    let audioCtx = null;
    function ctxAudio() {
      if (!audioCtx) audioCtx = new (window.AudioContext || window.webkitAudioContext)();
      if (audioCtx.state === 'suspended') audioCtx.resume();
      return audioCtx;
    }
    function freqNota(nota) {
      const m = nota.match(/^([A-Ga-g])([#b])?([0-8])$/);
      if (!m) return 440;
      const mapB = { 'Db': 'C#', 'Eb': 'D#', 'Gb': 'F#', 'Ab': 'G#', 'Bb': 'A#' };
      const k = mapB[m[1].toUpperCase() + (m[2] || '')] || (m[1].toUpperCase() + (m[2] || ''));
      return (baseFreq[k] || 440) * Math.pow(2, parseInt(m[3], 10) - 4);
    }
    function tocarTono(nota, dur = 0.35, delay = 0) {
      const c = ctxAudio();
      const osc = c.createOscillator();
      const gain = c.createGain();
      osc.type = 'triangle';
      const t0 = c.currentTime + delay;
      osc.frequency.setValueAtTime(freqNota(nota), t0);
      gain.gain.setValueAtTime(0.001, t0);
      gain.gain.linearRampToValueAtTime(0.35, t0 + 0.02);
      gain.gain.exponentialRampToValueAtTime(0.0001, t0 + dur);
      osc.connect(gain); gain.connect(c.destination);
      osc.start(t0); osc.stop(t0 + dur);
    }
    function insertar(txt) {
      const el = document.getElementById("cajaNotas");
      el.value = el.value + (el.value.trim() ? " " : "") + txt;
    }
    function resaltar(nota) {
      const m = nota.match(/^([A-Ga-g])([#b])?([0-8])$/);
      if (!m) return;
      const k = m[1].toUpperCase() + (m[2] || '');
      const el = document.querySelector(`[data-k="${k}"]`);
      if (el) {
        el.classList.add("active");
        setTimeout(() => el.classList.remove("active"), 240);
      }
    }
    function montarPiano() {
      const p = document.getElementById("piano");
      p.innerHTML = "";
      ['C','D','E','F','G','A','B'].forEach(b => {
        const d = document.createElement("div");
        d.className = "wkey"; d.dataset.k = b; d.innerText = b;
        d.onclick = () => {
          const n = `${b}${document.getElementById("octava").value}`;
          tocarTono(n); insertar(n);
          d.classList.add("active"); setTimeout(() => d.classList.remove("active"), 180);
        };
        p.appendChild(d);
      });
      [{k:'C#',l:56},{k:'D#',l:136},{k:'F#',l:296},{k:'G#',l:376},{k:'A#',l:456}].forEach(bk => {
        const d = document.createElement("div");
        d.className = "bkey"; d.dataset.k = bk.k; d.style.left = bk.l + "px"; d.innerText = bk.k;
        d.onclick = (e) => {
          e.stopPropagation();
          const n = `${bk.k}${document.getElementById("octava").value}`;
          tocarTono(n); insertar(n);
          d.classList.add("active"); setTimeout(() => d.classList.remove("active"), 180);
        };
        p.appendChild(d);
      });
    }
    function dibujar(notas) {
      const div = document.getElementById("pentagrama");
      div.innerHTML = "";
      if (!notas || !notas.length) return;
      const r = new Vex.Flow.Renderer(div, Vex.Flow.Renderer.Backends.SVG);
      const compases = [];
      for (let i = 0; i < notas.length; i += 4) compases.push(notas.slice(i, i + 4));
      const w = 230;
      r.resize(Math.max(650, compases.length * w + 30), 145);
      const ctx = r.getContext();
      let x = 15;
      compases.forEach((grp, idx) => {
        const st = new Vex.Flow.Stave(x, 30, w);
        if (idx === 0) st.addClef("treble").addTimeSignature("C");
        st.setContext(ctx).draw();
        const vNotes = grp.map(n => {
          const m = n.match(/^([A-Ga-g])([#b])?([0-8])$/);
          return new Vex.Flow.StaveNote({
            keys: [`${(m?m[1]:'c').toLowerCase()}${(m&&m[2])||''}/${(m&&m[3])||'4'}`],
            duration: "q"
          });
        });
        const v = new Vex.Flow.Voice({ num_beats: vNotes.length, beat_value: 4 });
        v.addTickables(vNotes);
        new Vex.Flow.Formatter().joinVoices([v]).format([v], w - 70);
        v.draw(ctx, st);
        x += w;
      });
    }
    async function procesarYReproducir() {
      const st = document.getElementById("status");
      st.innerText = "Procesando en Python...";
      try {
        const resp = await fetch("/analizar", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ notas: document.getElementById("cajaNotas").value })
        });
        const data = await resp.json();
        if (data.status === "success") {
          st.innerText = `✔ ${data.eventos.length} eventos listos a ${data.tempo} BPM`;
          document.getElementById("lilypondOut").innerText = data.lilypond || "";
          dibujar(data.notas);
          const beat = 60 / Math.max(20, Math.min(300, data.tempo || 120));
          data.eventos.forEach(ev => {
            const delay = ev.inicio * beat;
            tocarTono(ev.nota, Math.max(0.15, ev.dur * beat * 0.9), delay);
            setTimeout(() => resaltar(ev.nota), delay * 1000);
          });
        } else {
          st.innerText = "✖ " + data.mensaje;
        }
      } catch (e) {
        st.innerText = "✖ Error de conexión con el servidor.";
      }
    }
    function guardarBzl() {
      const blob = new Blob([document.getElementById("cajaNotas").value], { type: "text/plain;charset=utf-8" });
      const u = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = u; a.download = "composicion_dos_manos.bzl";
      document.body.appendChild(a); a.click(); document.body.removeChild(a);
      URL.revokeObjectURL(u);
    }
    montarPiano();
  </script>
</body>
</html>
"""

COMPOSICION_BZL = """
tempo 110

canal 1
clave "sol"
E4 F4 G4 A4 G4 F4 E4 D4 C4 D4 E4 F4 G4 A4 G4 E4

canal 2
clave "fa"
instrumento "bajo"
C3 silencio G2 silencio C3 silencio G2 silencio A2 silencio E2 silencio F2 silencio G2 silencio
"""

TEST_ACTIVIDAD2 = """
import os
from bazilio import ejecutar, a_lilypond, a_midi, ErrorBazilio


def test_canales_clave_y_silencio():
    codigo = '''
    tempo 110
    canal 1
    clave "sol"
    E4 F4 G4 A4
    canal 2
    clave "fa"
    instrumento "bajo"
    C3 silencio G2 silencio
    '''
    estado = ejecutar(codigo)
    assert estado["tempo"] == 110
    assert estado["canales"][1]["clave"] == "sol"
    assert estado["canales"][2]["clave"] == "fa"
    assert estado["canales"][2]["instrumento"] == 32
    assert len(estado["canales"][1]["eventos"]) == 4
    assert len(estado["canales"][2]["eventos"]) == 2
    assert estado["canales"][2]["eventos"][1]["inicio"] == 2


def test_lilypond_piano_staff_y_silencios():
    codigo = '''
    canal 1
    clave "sol"
    C4 D4
    canal 2
    clave "fa"
    C3 silencio G2
    '''
    ly = a_lilypond(ejecutar(codigo))
    assert "\\\\new PianoStaff" in ly
    assert "\\\\clef treble" in ly
    assert "\\\\clef bass" in ly
    assert "r4" in ly


def test_lilypond_staff_group_tres_canales():
    codigo = '''
    canal 1
    C4
    canal 2
    E4
    canal 3
    G4
    '''
    ly = a_lilypond(ejecutar(codigo))
    assert "\\\\new StaffGroup" in ly


def test_midi_generado_y_rango_canal():
    out = "test_dos_manos.mid"
    codigo = open("composicion_dos_manos.bzl", encoding="utf-8").read()
    a_midi(ejecutar(codigo), out)
    assert os.path.exists(out)
    assert os.path.getsize(out) > 0
    os.remove(out)

    try:
        ejecutar("canal 9\\nC4")
        assert False, "Debio lanzar ErrorBazilio"
    except ErrorBazilio:
        pass
"""

REQUIREMENTS_TXT = """
flask==3.0.3
antlr4-python3-runtime==4.13.2
mido==1.3.2
gunicorn==22.0.0
pytest==8.3.3
"""

PROCFILE = """
web: gunicorn app:app
"""

DOC_MD = """# Documentacion — Actividad 2: Varios canales y clave de Fa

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
"""


def main():
    write_file("Music.g4", MUSIC_G4)
    write_file("bazilio/__init__.py", BAZILIO_INIT)
    write_file("bazilio/lenguaje.py", BAZILIO_LENGUAJE)
    write_file("bazilio/musica.py", BAZILIO_MUSICA)
    write_file("app.py", APP_PY)
    write_file("templates/index.html", INDEX_HTML)
    write_file("composicion_dos_manos.bzl", COMPOSICION_BZL)
    write_file("pruebas/test_actividad2.py", TEST_ACTIVIDAD2)
    write_file("requirements.txt", REQUIREMENTS_TXT)
    write_file("Procfile", PROCFILE)
    write_file("DOCUMENTACION_ACTIVIDAD2.md", DOC_MD)

    if shutil.which("antlr4"):
        print("[RUN] Generando parser con CLI Python antlr4...")
        subprocess.run(["antlr4", "-Dlanguage=Python3", "-visitor", "Music.g4"], cwd=ROOT, check=True)
    else:
        print("[INFO] CLI 'antlr4' no instalado; el interprete Python usara su parser nativo sin requerir Java.")

    subprocess.run(
        [
            sys.executable,
            "-c",
            "from bazilio import ejecutar, a_lilypond, a_midi; "
            "est = ejecutar(open('composicion_dos_manos.bzl', encoding='utf-8').read()); "
            "open('composicion_dos_manos.ly', 'w', encoding='utf-8').write(a_lilypond(est)); "
            "a_midi(est, 'composicion_dos_manos.mid'); "
            "print('[OK] Generados composicion_dos_manos.ly y composicion_dos_manos.mid')",
        ],
        cwd=ROOT,
        check=True,
    )

    subprocess.run([sys.executable, "-m", "pytest", "pruebas/test_actividad2.py", "-v"], cwd=ROOT)


if __name__ == "__main__":
    main()
