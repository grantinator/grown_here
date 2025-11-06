from __future__ import annotations
from dataclasses import dataclass
from typing import ClassVar


TPQN: int = 480  # Ticks per Quarter Note
MIN_OCTAVE: int = 0
MAX_OCTAVE: int = 8
NOTE_TO_SEMITONE: dict[str, int] = {
    "C": 0,
    "C#": 1,
    "Db": 1,
    "D": 2,
    "D#": 3,
    "Eb": 3,
    "E": 4,
    "F": 5,
    "F#": 6,
    "Gb": 6,
    "G": 7,
    "G#": 8,
    "Ab": 8,
    "A": 9,
    "A#": 10,
    "Bb": 10,
    "B": 11,
}

SEMITONE_TO_NOTE = {semitone: name for name, semitone in NOTE_TO_SEMITONE.items()}


@dataclass(frozen=True)
class Note:
    note: str
    octave: int
    duration: float  # seconds

    def __post_init(self) -> None:
        if self.note not in NOTE_TO_SEMITONE:
            raise ValueError(f"Invalid note {self.note}")
        if not (MIN_OCTAVE <= self.octave <= MAX_OCTAVE):
            raise ValueError(f"Invalid octave {self.octave}")

    @property
    def pitch(self) -> int:
        """Convert note to a MIDI pitch.

        Notes in octave 0 are [0, 11] (12 notes with duplicates e.g. Db and C# are the same tone).
        Official formula is: MIDI Pitch = (octave + 1) × 12 + semitone_offset
        """
        return NOTE_TO_SEMITONE[self.note] + (self.octave + 1) * 12

    def ticks(self, tempo_bpm: float = 120) -> int:
        """Convert MIDI note to MIDI ticks.
        There are 480 ticks in a quarter note.
        """
        # TODO: This assumes one beat = one quarter note. the unit conversion here says

        seconds_per_quarter_note = 60 / tempo_bpm
        beats = self.duration / seconds_per_quarter_note

        return int(beats * TPQN)
