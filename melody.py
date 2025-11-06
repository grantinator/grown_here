import uuid
import mido
import pygame
import tempfile

from dataclasses import dataclass, field
from typing import List, ClassVar

from mido import Message, MidiFile, MidiTrack, MetaMessage
from note import Note


freq = 44100  # audio CD quality
bitsize = -16  # unsigned 16 bit
channels = 2  # 1 is mono, 2 is stereo
buffer = 1024  # number of samples


def play_music(midi_filename):
    """Stream music_file in a blocking manner"""

    pygame.mixer.init(freq, bitsize, channels, buffer)
    pygame.mixer.music.set_volume(0.8)

    clock = pygame.time.Clock()
    pygame.mixer.music.load(midi_filename)
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        clock.tick(30)


@dataclass
class Melody:
    notes: List[Note]
    tempo: float = 120
    title: str = field(
        default_factory=lambda: str(uuid.uuid4())[: Melody.DEFAULT_TITLE_LEN]
    )

    DEFAULT_TITLE_LEN: ClassVar[int] = 8

    @classmethod
    def from_strings(
        cls, note_strs: List[str], duration: float = 0.2, tempo: float = 120
    ):
        notes = []

        for note in note_strs:
            note_name = "".join(filter(str.isalpha, note)) + (
                "#" if "#" in note else "b" if "b" in note else ""
            )
            note_octave = int("".join(filter(str.isdigit, note)))
            notes.append(Note(note_name, note_octave, duration))

        return cls(notes=notes, tempo=tempo)

    def append_note(self, note: Note):
        self.notes.append(note)

    def insert_note(self, index: int, note: Note):
        if index > len(self.notes):
            raise Exception(
                f"Cannot insert to idx {index} outside of the number of notes={len(self.notes)}."
            )

        self.notes[index] = note

    def play(self):
        mid = MidiFile()
        track = MidiTrack()
        mid.tracks.append(track)
        track.append(MetaMessage("set_tempo", tempo=mido.bpm2tempo(self.tempo)))

        for note in self.notes:
            print(f"Inserting note {note}")
            track.append(
                Message(
                    "note_on",
                    note=note.pitch,
                    time=0,
                )
            )
            track.append(
                Message("note_off", note=note.pitch, time=note.ticks(self.tempo))
            )

        with tempfile.NamedTemporaryFile(delete=False, suffix=".mid") as f:
            mid.save(f.name)
            filename = f.name
            print(f"Saved: {filename}")

        print(f"Playing {filename}...")
        play_music(filename)

        return filename
