from note import Note
from melody import Melody
from melody_generator import MelodyGenerator
from engine import Engine


if __name__ == "__main__":
    MELODY_LEN = 10
    GENERATIONS = 3
    TEMPO = 110

    ga_engine = Engine(10, MELODY_LEN, TEMPO, GENERATIONS)
    top_candidate = ga_engine.run()
    top_candidate[0].play()
