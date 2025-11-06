from melody import Melody
from note import Note, NOTE_TO_SEMITONE, SEMITONE_TO_NOTE
from typing import List, Generator

# intervals for the for the internal notes of a major/minor scale.
MAJOR_SCALE_INTERVALS = [2, 2, 1, 2, 2, 2]
MINOR_SCALE_INTERVALS = [2, 1, 2, 2, 1, 2]

SCALES = [MAJOR_SCALE_INTERVALS, MINOR_SCALE_INTERVALS]


class Evaluator:

    def melody_in_key(self, melody: Melody) -> bool:
        def generate_scale(root: str, intervals: List[int]) -> Generator[str]:
            curr_semitone = NOTE_TO_SEMITONE[root]

            for interval in intervals:
                next_semitone = (curr_semitone + interval) % (
                    len(SEMITONE_TO_NOTE.keys()) // 2
                )  # SEMITONE_TO_NOTE has 24 notes bc it records C# and Db.
                yield SEMITONE_TO_NOTE[next_semitone]
                curr_semitone = next_semitone

        melody_note_names = set([note.note for note in melody.notes])

        if len(melody_note_names) > 7:
            return False

        for root in NOTE_TO_SEMITONE.keys():
            for interval_pattern in SCALES:
                for scale_note in generate_scale(root, interval_pattern):
                    if scale_note not in melody_note_names:
                        break
                else:
                    # Loop completed without breaking so we made it through a scale.
                    print(
                        f"Found matching scale {root} for melody {melody_note_names}!"
                    )
                    return True

        return False

    def evaluate(self, melody: Melody):
        """Returns a fitness score in range [0.0, 1.0]. Fitness is based on many heuristics I am figuring out."""

        return self.melody_in_key(melody)
