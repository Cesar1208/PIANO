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
    limpio = re.sub(r"//[^\r\n]*", " ", limpio)

    instrucciones = []
    for raw_line in limpio.splitlines():
        line = raw_line.strip()
        if not line:
            continue

        m_canal = re.match(r"^canal\s+(.+)$", line, flags=re.IGNORECASE)
        if m_canal:
            expr_str = m_canal.group(1).strip()
            m_paren = re.fullmatch(r"\(\s*([0-9]+)\s*\)", expr_str)
            if m_paren:
                val = int(m_paren.group(1))
            elif re.fullmatch(r"[0-9]+", expr_str):
                val = int(expr_str)
            else:
                raise ErrorBazilio("Se esperaba un numero entero en canal.")
            instrucciones.append(("canal", val))
            continue

        m_clave = re.match(r'^clave\s+"([^"\r\n]*)"$', line, flags=re.IGNORECASE)
        if m_clave:
            instrucciones.append(("clave", m_clave.group(1)))
            continue

        if re.fullmatch(r"silencio", line, flags=re.IGNORECASE):
            instrucciones.append(("silencio", None))
            continue

        m_tempo = re.match(r"^tempo\s+([0-9]+)$", line, flags=re.IGNORECASE)
        if m_tempo:
            instrucciones.append(("tempo", int(m_tempo.group(1))))
            continue

        m_inst_txt = re.match(r'^instrumento\s+"([^"\r\n]*)"$', line, flags=re.IGNORECASE)
        if m_inst_txt:
            instrucciones.append(("inst_txt", m_inst_txt.group(1)))
            continue

        m_inst_num = re.match(r"^instrumento\s+([0-9]+)$", line, flags=re.IGNORECASE)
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
