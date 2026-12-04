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
        inst_line = f'    \\set Staff.midiInstrument = #"{NOMBRE_LILYPOND[canal["instrumento"]]}"\n'

    elementos = []
    fin = 0
    for evento in sorted(canal["eventos"], key=lambda e: e["inicio"]):
        if evento["inicio"] > fin:
            elementos.extend(["r4"] * (evento["inicio"] - fin))
        elementos.append(a_lilypond_nota(evento["nota"]))
        fin = evento["inicio"] + evento["dur"]

    cuerpo = " ".join(elementos) if elementos else "r4"
    return (
        f'  \\new Staff = "canal{num_canal}" {{\n'
        f'    \\clef {clef}\n'
        f'{inst_line}'
        f'    \\absolute {{\n'
        f'      {cuerpo}\n'
        f'    }}\n'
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

    staves = "\n".join(_voz(num, datos) for num, datos in canales_activos)
    contenedor = "PianoStaff" if len(canales_activos) == 2 else "StaffGroup"
    tempo = estado.get("tempo", 120)

    return (
        '\\version "2.24.0"\n'
        "\\score {\n"
        f"  \\new {contenedor} <<\n"
        f"{staves}\n"
        "  >>\n"
        "  \\layout { }\n"
        f"  \\midi {{ \\tempo 4 = {tempo} }}\n"
        "}\n"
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
    midi_val = (octava + 1) * 12 + NOTAS_SEMITONOS[letra] + delta
    return max(0, min(127, midi_val))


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
            tick_inicio = int(ev["inicio"] * 480)
            tick_fin = int((ev["inicio"] + ev["dur"]) * 480)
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
