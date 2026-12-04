\version "2.24.0"
\score {
  \new PianoStaff <<
  \new Staff = "canal1" {
    \clef treble
    \set Staff.midiInstrument = #"acoustic grand"
    \absolute {
      e'4 f'4 g'4 a'4 g'4 f'4 e'4 d'4 c'4 d'4 e'4 f'4 g'4 a'4 g'4 e'4
    }
  }
  \new Staff = "canal2" {
    \clef bass
    \set Staff.midiInstrument = #"acoustic bass"
    \absolute {
      c4 r4 g,4 r4 c4 r4 g,4 r4 a,4 r4 e,4 r4 f,4 r4 g,4
    }
  }
  >>
  \layout { }
  \midi { \tempo 4 = 110 }
}
