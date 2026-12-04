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
