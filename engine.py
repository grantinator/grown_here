from typing import List
from melody import Melody
from melody_generator import MelodyGenerator
from evaluator import Evaluator
from note import Note
import heapq


class Population:
    def __init__(self, size: int, melody_len: int, evaluator: Evaluator):
        self.individuals: List[Melody] = []
        self.size = size
        self.melody_len = melody_len
        self.evaluator: Evaluator = evaluator
        self.top_melodies: List[tuple[float, Melody]] = []  # Score, melody

    def initialize(self, tempo: int):
        """Fills self.individuals with randomly generated melodies."""
        self.individuals = [MelodyGenerator.generate_melody(self.melody_len, tempo)]

    def get_fittest(self, top_n: int = 1) -> List[Melody]:
        if not self.top_melodies:
            for melody in self.individuals:
                heapq.heappush(
                    self.top_melodies, (-self.evaluator.evaluate(melody), melody)
                )

        return [e[1] for e in heapq.nlargest(top_n, self.top_melodies)]

    def add_individual(self, melody: Melody):
        self.individuals.append(melody)
        heapq.heappush(self.top_melodies, (-self.evaluator.evaluate(melody), melody))


class Engine:
    def __init__(
        self, population_size: int, melody_len: int, tempo: int, generations: int
    ):
        self.population_size = population_size
        self.melody_len = melody_len
        self.tempo = tempo
        self.generations = generations

    def run(self):
        """
        Run the GA loop for the specified number of generations.
        """

        n = 3
        evaluator = Evaluator()
        population = Population(self.population_size, self.melody_len, evaluator)

        for gen in range(self.generations):
            population.initialize(self.tempo)  # Get fitness scores.

            top_n: List[Melody] = population.get_fittest(n)

            for i in range(len(top_n)):
                for j in range(i + 1, len(top_n)):
                    melody_a: Melody = top_n[i]
                    melody_b: Melody = top_n[j]

                    # Crossover step. Just take the first half of melody A and second half of melody B for now.
                    new_melody_notes: List[Note] = (
                        melody_a.notes[: (self.melody_len // 2)]
                        + melody_b.notes[(self.melody_len // 2) :]
                    )

                    population.add_individual(Melody(new_melody_notes, self.tempo))

        return population.get_fittest(1)
