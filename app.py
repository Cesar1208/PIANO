from flask import Flask, render_template, request, jsonify
from antlr4 import *
from MusicLexer import MusicLexer
from MusicParser import MusicParser
from MusicVisitor import MusicVisitor

app = Flask(__name__)

class MusicEvalVisitor(MusicVisitor):
    def __init__(self):
        self.parsed_notes = []

    def visitNoteExpr(self, ctx):
        note_text = ctx.NOTE().getText()
        self.parsed_notes.append(note_text)
        return note_text

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analizar', methods=['POST'])
def analizar():
    data = request.json
    texto = data.get("notas", "")
    try:
        input_stream = InputStream(texto)
        lexer = MusicLexer(input_stream)
        stream = CommonTokenStream(lexer)
        parser = MusicParser(stream)
        tree = parser.song()
        
        visitor = MusicEvalVisitor()
        visitor.visit(tree)
        
        return jsonify({
            "status": "success", 
            "notas": visitor.parsed_notes
        })
    except Exception as e:
        return jsonify({
            "status": "error", 
            "mensaje": str(e)
        }), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)