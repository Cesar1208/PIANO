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
    assert "\\new PianoStaff" in ly
    assert "\\clef treble" in ly
    assert "\\clef bass" in ly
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
    assert "\\new StaffGroup" in ly


def test_midi_generado_y_rango_canal():
    out = "test_dos_manos.mid"
    codigo = open("composicion_dos_manos.bzl", encoding="utf-8").read()
    a_midi(ejecutar(codigo), out)
    assert os.path.exists(out)
    assert os.path.getsize(out) > 0
    os.remove(out)

    try:
        ejecutar("canal 9\nC4")
        assert False, "Debio lanzar ErrorBazilio"
    except ErrorBazilio:
        pass
