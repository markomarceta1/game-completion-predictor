
# Game Completion Predictor

Why do most players never finish the games they buy? This project uses Steam achievement data to measure how many players actually reach the end of 24 story-driven games, then tests which game features predict completion.

## Data

- **Steam achievements:** % of players who unlocked each game's "story complete" achievement (verified per game)
- **HowLongToBeat:** hours to finish the main story and main + extras
- **SteamSpy:** median and average playtime, user tags (used to score how open-world a game is)

## Key findings

- **Longer games get finished less.** Main-story length vs. completion: r = -0.51
- **More side content means lower completion.** Side-content ratio (main + extras ÷ main): r = -0.51
- **Open-world games are finished less often.** 30.3% average completion vs. 36.7% for non-open-world games
- Completion ranged from 59.9% (Spider-Man: Miles Morales) to 9.6% (Assassin's Creed Valhalla)

![Completion rates](images/completion_rates.png)
![Length vs completion](images/length_vs_completion.png)

## Project structure

- `story_labels.csv`: the story-completion achievement and % for each game
- `game_features.csv`: length, playtime, open-world score, side-content ratio, release year
- `00_summary.ipynb`: completion table and chart
- `01_features.ipynb`: feature building and correlations
- `games/`: per-game notebooks

## Limitations

- 24 games is a small sample, so these are correlations, not causation.
- Some achievement %s are lower bounds (Cyberpunk 2077, Sekiro).
- HLTB values were filled manually where the API failed.

## Next steps

- Expand to 100+ games
- Build a model to predict completion rate from game features
