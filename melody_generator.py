import random
import math

from dataclasses import dataclass
from note import Note, NOTE_TO_SEMITONE, MIN_OCTAVE, MAX_OCTAVE, SEMITONE_TO_NOTE
from melody import Melody

SEED = 12345
MIN_DURATION = 0.2
MAX_DURATION = 1.5


@dataclass
class MelodyGenerator:
    def __post__init__(self):
        random.seed(SEED)

    @staticmethod
    def _sample_range(min=0, max=1):
        rand = random.random()

        return math.floor(rand * (max - min + 1)) + min

    @staticmethod
    def sample_note() -> Note:

        octave_sample = MelodyGenerator._sample_range(min=MIN_OCTAVE, max=MAX_OCTAVE)
        note_sample = MelodyGenerator._sample_range(max=11)  # 11 unique semitones
        duration_sample = MelodyGenerator._sample_range(
            min=MIN_DURATION, max=MAX_DURATION
        )

        return Note(SEMITONE_TO_NOTE[note_sample], octave_sample, duration_sample)

    @staticmethod
    def generate_melody(length: int, tempo: float, title: str = "") -> Melody:
        notes = [MelodyGenerator.sample_note() for _ in range(length)]

        return Melody(notes, tempo, title)
