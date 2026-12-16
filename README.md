# Game Completion Predictor

Why do most players never finish the games they buy? This project uses Steam achievement data to measure how many players actually reach the end of 24 story-driven games, then tests which game features predict completion.

## Data

- **Steam achievements:** % of players who unlocked each game's "story complete" achievement (verified per game)
- **HowLongToBeat:** hours to finish the main story and main + extras
- **SteamSpy:** median and average playtime, user tags (used to score how open-world a game is)

## Key findings

- **Longer games get finished less.** Main-story length vs. completion: r = -0.50
- **More side content means lower completion.** Side-content ratio (main + extras ÷ main): r = -0.50
- **Open-world games are finished less often.** 30.4% average completion vs. 38.1% for non-open-world games
- **Completion varies a lot.** 60.0% (Resident Evil 4 and Spider-Man: Miles Morales) to 9.6% (Assassin's Creed Valhalla)![Completion rates](images/completion_rates.png)

![Length vs completion](images/length_vs_completion.png)

## Model

A linear regression uses four features—main-story hours from HowLongToBeat, side-content ratio, open-world score, and release year—to predict the percentage of Steam players who finish the main story. Because the dataset has only 24 games, the model was evaluated with leave-one-out cross-validation.

It produced a mean absolute error of 8.39 percentage points, compared with 10.67 points for a baseline that always predicts the training-fold average. The R² was 0.36.

| Game                      | Actual | Predicted | One-line reason                              |
| ------------------------- | -----: | --------: | -------------------------------------------- |
| Elden Ring                |   40.5 |      20.2 | Players stick with it despite the difficulty |
| It Takes Two              |   30.4 |      50.0 | Co-op only, so it needs a partner to finish  |
| Spider-Man: Miles Morales |   59.9 |      40.6 | Short and story-focused                      |

![Predicted vs actual story completion](images/predicted_vs_actual.png)

## Where players quit

Lining up each game's story achievements in order shows where players drop off, not just how many finish.

![Story drop-off curves](images/dropoff_curves.png)

- **Most quitting happens early.** God of War drops from 100% to about 63% in the first quarter of the story, then loses only about 16 more points over the rest of the game.
- **About 24% of Resident Evil 4 owners never beat the first boss.**
- **Miles Morales holds players best:** about 60% reach the ending.

*Caveat: the x-axis is checkpoint order, not hours played, so progress % is approximate.*

## How I used AI

- I used GitHub Copilot to write the data-pulling and modeling code.
- I picked the story-end achievement for each game and verified every label myself on SteamDB because the first AI-generated labels were often wrong.
- I caught a bug where numeric achievement IDs such as "10" and "12" did not match Steam's names.
- I also changed Resident Evil 4's label from a Standard-difficulty achievement to the any-difficulty final boss achievement.
- AI writes code; I own the labels and check the outputs.

## Project structure

- `story_labels.csv`: the story-end achievement for each game (the % is pulled live from Steam)
- `game_features.csv`: length, playtime, open-world score, side-content ratio, release year
- `00_summary.ipynb`: completion table and chart
- `01_features.ipynb`: feature building and correlations
- `02_model.ipynb`: linear regression with leave-one-out evaluation
- `03_dropoff.ipynb`: story drop-off curves for three games
- `story_chapters.csv`: ordered story-achievement checkpoints for drop-off analysis
- `games/`: per-game notebooks

## Limitations

- 24 games is a small sample, so these are correlations, not causation.
- Some achievement %s are lower bounds (Cyberpunk 2077, Sekiro).
- HLTB values were filled manually where the API failed.
- Achievement %s are pulled live from Steam and shift slightly over time (numbers here are from Dec 14, 2026).

## Next steps

- Expand drop-off curves to more games.
- Expand to 100+ games
- Add a co-op feature (It Takes Two was a big miss)
