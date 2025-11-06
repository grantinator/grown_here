## My attempt at using genetic algorithms to generate melodies!

### Currently,
this is just the infrastructure/engine for running a full pipeline of generating random melodies, evaluating their fitness, combining the top melodies. It uses some very basic heuristics for fitness
like whether or not all the notes are in a single scale, and the genetic combination is super simple (just smashes too melodies together).

### Next,
1. I need to focus on better ways to combine two good melodies to create a better one. Could be by choosing 'good' segments and combining those or something.
2. I should improve the heuristics I use for evaluation to things like the size of the interval jumps, detecting arpeggios etc.
