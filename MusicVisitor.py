# Generated from Music.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .MusicParser import MusicParser
else:
    from MusicParser import MusicParser

# This class defines a complete generic visitor for a parse tree produced by MusicParser.

class MusicVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by MusicParser#song.
    def visitSong(self, ctx:MusicParser.SongContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MusicParser#noteExpr.
    def visitNoteExpr(self, ctx:MusicParser.NoteExprContext):
        return self.visitChildren(ctx)



del MusicParser