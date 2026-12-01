# 30k Songs Analysis

CSC17104 - Programming for Data Science, Final Project.

## Team

| Member | Student ID | Questions owned | Other tasks |
|---|---|---|---|
| Vo Thai Thanh | 24122023 | Q4, Q6 | Data collection & EDA (`01a`, `01b`), shared code in `src/` |
| Nguyen Tuan Lam | 24122006 | Q1, Q3 | `01b` sections 2.3–2.6; notebooks `02_q1_variants`, `02_q3_genre_longevity` |
| Nguyen Duc Tam | 24122013 | Q2, Q5 | Notebooks `02_q2_vocal_instrumental`, `02_q5_major_minor` |

## Dataset

- **Name:** 30000 Spotify Songs
- **Source:** TidyTuesday 2020-01-21 - https://github.com/rfordatascience/tidytuesday/tree/master/data/2020/2020-01-21 (also on Kaggle: https://www.kaggle.com/datasets/joebeachcapital/30000-spotify-songs)
- **Collected by / how:** Kaylin Pavlik, via the Spotify Web API with the R package `spotifyr`, from public playlists; published by the R4DS community (TidyTuesday) on 2020-01-21. The Kaggle copy was re-uploaded by Joakim Arvidsson in 2023. Details in `01a`.
- **License:** TidyTuesday repository: CC0-1.0. Kaggle copy: Open Database License (ODbL v1.0).
- **Related public notebooks:**
  - Adam Miller, *Classifying Songs by Genre using its Features* (UC Irvine Math 10, 2024) - https://rayzhangzirui.github.io/math10sp24/final_project_demo/milleradamchristopher.html. Looks at correlations between features and uses k-means clustering to group songs by genre. Our Q6 is supervised (labels known), splits train/test by artist to avoid leakage, compares models by macro-F1 and analyses errors on multi-genre tracks.
  - Calum Webb, *Tidy Tuesday 21/01/2020: Spotifyr. Hierarchical clusters of popular songs by audio features* - https://cjrwebb.github.io/posts/spotifyr/. A dendrogram of popular songs from hierarchical clustering on audio features, made as a visualisation. We do not cluster; our questions test trends and popularity gaps with confidence intervals.

## Questions

| # | Question | Owner | Type | Criteria |
|---|---|---|---|---|
| Q1 | How do variants (remix, remaster, edit, live, acoustic) and featured-artist songs differ from originals in popularity and audio features? | Nguyen Tuan Lam | non-ML | D3, D4, D5, D6 |
| Q2 | Within the same genre, are instrumental songs and speech-heavy songs less popular on Spotify? | Nguyen Duc Tam | non-ML | D3, D4, D5, D6 |
| Q3 | Which genre keeps its older songs popular the longest? | Nguyen Tuan Lam | non-ML | D2, D4, D5, D6 |
| Q4 | Are songs getting shorter in the streaming era, and are shorter songs more popular? | Vo Thai Thanh | non-ML | D2, D4, D6 |
| Q5 | Within each subgenre, are minor-key songs sadder (lower valence), less danceable and less popular than major-key songs? | Nguyen Duc Tam | non-ML | D4, D5, D6 |
| Q6 | Can audio features predict a song's genre? | Vo Thai Thanh | ML | D6 |

## References

Methods used in Q2, Q4, Q5 and Q6 follow the official documentation below.

- Dataset and column definitions: TidyTuesday README (link above); Spotify Web API, audio features - https://developer.spotify.com/documentation/web-api/reference/get-audio-features
- Spearman correlation (Q4): `scipy.stats.spearmanr` - https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.spearmanr.html
- Bootstrap percentile confidence interval (Q2, Q4, Q5): B. Efron, R. Tibshirani, *An Introduction to the Bootstrap*, Chapman & Hall, 1993 (ch. 13)
- Mann–Whitney U test (Q2, Q5): `scipy.stats.mannwhitneyu` - https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.mannwhitneyu.html
- Rank-biserial correlation as effect size for Mann–Whitney (Q2, Q5): D. S. Kerby, "The simple difference formula: an approach to teaching nonparametric correlation", *Comprehensive Psychology* 3, 2014
- Thresholds for `instrumentalness` (0.5) and `speechiness` (0.33, 0.66) (Q2): Spotify Web API, audio features (link above)
- Cross-validation with groups, `GroupKFold`, `StratifiedGroupKFold` (Q6) - https://scikit-learn.org/stable/modules/cross_validation.html
- `Pipeline`, `ColumnTransformer` (Q6) - https://scikit-learn.org/stable/modules/compose.html
- `HistGradientBoostingClassifier` (Q6) - https://scikit-learn.org/stable/modules/ensemble.html
- Macro-averaged F1 (Q6) - https://scikit-learn.org/stable/modules/model_evaluation.html
- Permutation importance (Q6) - https://scikit-learn.org/stable/modules/permutation_importance.html

## Key findings

- **Q1:** Songs with a featured artist have a median popularity 12 points higher (53 vs 41), and the gap holds in all 6 genres. Against the original version of the same song, a remix scores 17 points lower, a live version 23 and an acoustic version 22. A remaster is slightly higher (+6 over 178 pairs), but its 95% CI [0, 13.5] touches 0, so the gain is not certain.
- **Q2:** Instrumental songs (instrumentalness > 0.5) have a median popularity 6–12 points lower than songs with vocals in `edm`, `latin`, `pop` and `r&b`, and the gap holds under other thresholds, without `popularity == 0` and within 2016–2020; it is not just because instrumental songs cluster in `edm`. In `rock` the gap disappears once `popularity == 0` songs are removed, and `rap` shows no gap. Speech-heavy songs show almost no gap overall (+1 point) because two opposite effects cancel out: more popular in `pop` (+13, only 79 songs), slightly less popular in `rap` (−4).
- **Q3:** Among songs released before 2000, `rock` (median 52) and `pop` (50.5) are equally popular: the gap of -1.5 has a 95% CI of [-5.5, 3]. `rock` stands out by size, with 2,076 old songs against 256 for `pop`. `r&b` loses the most. The dip in the 2000s comes mostly from songs with `track_popularity == 0`.
- **Q4:** Median song length fell from 4.61 minutes (1990) to 3.21 minutes (2019), and every genre got shorter during 2010–2020. Within 2016–2020, songs of 2.5–3.5 minutes are more popular than songs over 4 minutes only in `pop` (+9), `edm` (+8) and `r&b` (+5); `rock`, `latin` and `rap` show no clear gap.
- **Q5:** "Minor key = sad" does not hold here: overall valence differs by −0.001, and 18 of 24 subgenres show no clear gap. Only two `rock` subgenres have sadder minor-key songs (−0.043), while in four hip-hop-related subgenres (`urban contemporary`, `gangster rap`, `hip pop`, `latin hip hop`) minor-key songs are happier (+0.030 to +0.053); all effects are small (|r| ≤ 0.11). Key is unrelated to popularity (22 of 24 subgenres show no clear gap), and the small danceability differences fade for songs released in 2016–2020.
- **Q6:** The best model (tuned `HistGradientBoosting`, split by artist) reaches macro-F1 0.5424 on the test set, against 0.0529 for a dummy baseline. `edm`, `rock` and `rap` are easy; `pop`, `latin` and `r&b` are hard. `tempo` and `danceability` matter most.

## How to run

```bash
conda env create -f environment.yml
conda activate songs30k
python -m src.download_data      # saves data/raw/spotify_songs.csv
jupyter lab                      # then run notebooks/ in order: 01 -> 02 -> 03
```

## Repository structure

```
README.md, environment.yml, LLM_USAGE.md
data/raw/, data/processed/   # not committed, created by src/download_data.py
src/                         # load.py (loading, genre rules), preprocess.py (derived columns, filters), download_data.py
notebooks/
  01a_collection_overview_numeric.ipynb        # data collection, overview, numeric columns
  01b_categorical_missing_relationships.ipynb  # categorical columns, missing values, relationships
  02_q<k>_<name>.ipynb                         # one per non-ML question (Q1-Q5)
  03_q6_genre_classification.ipynb             # ML question
slides.pdf
```

## How we work with Git

Individual grades are based partly on the Git history, so everyone commits their own work from their own GitHub account.

### One-time setup

```bash
git clone https://github.com/tthanh1223/30k_Songs_Analysis.git
cd 30k_Songs_Analysis
git config user.name  "<your name>"            # must match your GitHub account
git config user.email "<your GitHub email>"
conda env create -f environment.yml
python -m src.download_data
```

### File ownership

Two people editing the same notebook almost always ends in a merge conflict that cannot be resolved cleanly, so each file has one owner.

| File | Owner |
|---|---|
| `notebooks/01a_*.ipynb`, `notebooks/01b_*.ipynb` | Vo Thai Thanh |
| `notebooks/02_q<k>_<name>.ipynb` (one per non-ML question) | question owner |
| `notebooks/03_q<k>_<name>.ipynb` (one per ML question) | question owner |
| `src/` (shared loading and cleaning functions) | Vo Thai Thanh |
| `README.md`, `slides.pdf` | All three members |

Want a change in a file you do not own? Ask its owner, or open an issue.

### Daily workflow

1. Never commit directly to `main`. Start from an up-to-date `main` and create a branch for your part:
   ```bash
   git switch main
   git pull
   git switch -c q1-<name>
   ```
2. Commit small, meaningful steps. Write messages that say what changed, e.g. `Q1: add bootstrap CI for genre trend`, not `update`.
   ```bash
   git add notebooks/02_q1_<name>.ipynb
   git commit -m "Q1: ..."
   git push -u origin q1-<name>
   ```
3. Open a pull request into `main`. Another member reads it, then merges. Keep pull requests small: one section of a question, not the whole question.
4. If `main` moved while you were working, update your branch before opening the pull request:
   ```bash
   git fetch
   git rebase origin/main
   git push --force-with-lease      # only on your own branch, never on main
   ```

### Notebooks and data

- `data/` is ignored. Everyone recreates it with `python -m src.download_data`. Processed data is produced by code, never committed.
- While working, clear outputs before committing to keep diffs small. `nbdime` (`nbdiff`) helps to read notebook diffs.
- Before submission, each owner runs **Restart & Run All** on their notebooks in order (01 → 02 → 03) and commits them with outputs.

## LLM usage

Following the course rules (Section 6 of the project spec):

- LLM tools are used **as a tutor only**: to explain concepts, error messages or library functions. They do not write our analysis, answers or reflections.
- Every member must be able to explain every line of the submission.
- Each **significant** use is recorded in `LLM_USAGE.md`, one row per use:

| Column | What to write |
|---|---|
| Date | `YYYY-MM-DD` |
| Member | who asked |
| Tool | e.g. ChatGPT, Claude, Copilot |
| What we asked | the question, in one sentence |
| How we used / changed the answer | what we kept, what we changed or rejected, and why |

- Significant = it shaped the content or code: a method, a question idea, a piece of code, a fix for a bug. Not significant: a quick syntax lookup, a typo fix, asking where a file is.
- Copied code or text from other sources (public notebooks, websites, other groups) is cited where it is used, and public notebooks on this dataset are listed in the Dataset section above.

- Keep track your LLM_USAGE on your local git = merge it at the end (be honest about your work)