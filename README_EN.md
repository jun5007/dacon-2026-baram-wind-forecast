[한국어 / Original README](README.md) | **English overview**

# BARAM 2026 wind power forecasting

Individual DACON competition entry; [official competition](https://dacon.io/competitions/official/236727/overview/) · [data](https://dacon.io/competitions/official/236727/data) · [evaluation](https://dacon.io/competitions/official/236727/overview/evaluation) · [leaderboard](https://dacon.io/competitions/official/236727/leaderboard).

## Results and method
Historical official record (checked December 25, 2026): Public 76th, 0.65569; final Private 43/985 (top 4.4%), 0.65307; 193 submissions. **Public notebook is a post-competition reconstruction, not the original submission.** Grid weather forecasts, spatial summaries, physical wind features and capacity-normalized LightGBM models are validated chronologically.

| 2024 forward validation | Score |
|---|---:|
| Hour/month median | 0.4082 |
| Wind-speed-only baseline | 0.5180 |
| LightGBM, basic weather | 0.6293 |
| LightGBM, physics features | 0.6293 |
| Limited correction | 0.6299 |

The historical three-seed comparison was trained through 2023. Physical correction added 0.0006; its 95% interval includes zero. 2024 may have informed rule design, so this is not a fully independent evaluation and is distinct from 2025 leaderboard results.

## Reproduction
[Notebook](BARAM2026_physics_forward_validation_LightGBM.ipynb), [data setup](data/README.md), Python 3.10+, numpy, pandas, LightGBM.
```bash
python scripts/verify_portfolio.py
python -m unittest discover -s tests -v
```
Synthetic metric and static checks do not reproduce leaderboard scores. Raw data, predictions, submission and model weights are not published. GPT assisted experiment review, Codex implementation and experiments, and Claude post-competition documentation.

## Further details
The original README remains the canonical full documentation; this concise English companion preserves the verified scope and limitations. [Portfolio](https://jun5007.github.io/) · [GitHub profile](https://github.com/jun5007)
