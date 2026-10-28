# Generated from Music.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .MusicParser import MusicParser
else:
    from MusicParser import MusicParser

# This class defines a complete listener for a parse tree produced by MusicParser.
class MusicListener(ParseTreeListener):

    # Enter a parse tree produced by MusicParser#song.
    def enterSong(self, ctx:MusicParser.SongContext):
        pass

    # Exit a parse tree produced by MusicParser#song.
    def exitSong(self, ctx:MusicParser.SongContext):
        pass


    # Enter a parse tree produced by MusicParser#noteExpr.
    def enterNoteExpr(self, ctx:MusicParser.NoteExprContext):
        pass

    # Exit a parse tree produced by MusicParser#noteExpr.
    def exitNoteExpr(self, ctx:MusicParser.NoteExprContext):
        pass



del MusicParser