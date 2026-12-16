# How seasonal are fashion catalogue labels?

COMP6601 final project, Sultan Qaboos University. The project measures how strongly colour and article type are associated with the season label in the Fashion Product Images catalogue, and tests whether a missing label can be predicted.

## Data

The dataset is not stored here. Download `styles.csv` from [Fashion Product Images Dataset](https://www.kaggle.com/datasets/paramaggarwal/fashion-product-images-dataset) (Param Aggarwal, Kaggle) under the terms on that page. The images are not needed.

## Run in Google Colab

1. Open `Fashion_Season_Analysis.ipynb` in Colab.
2. Choose *Runtime > Run all*.
3. Upload `styles.csv` when asked. The full run takes about 10 minutes.

## Run on a computer

```bash
pip install -r requirements.txt
mkdir -p data            # put styles.csv here
jupyter nbconvert --to notebook --execute --inplace Fashion_Season_Analysis.ipynb
python make_trend_table.py
python make_poster_figures.py
cp figures/fig*.pdf report/figures/
cd report && latexmk -pdf main.tex
```

## What produces what

| Output | Notebook section |
|---|---|
| Figure 1 (season by year) | 3 |
| Table 2 and Figures 3–4 (association, residuals) | 4 |
| Figure 5 (subgroups) | 5 |
| Figure 6 and Table A.1 (colour trends) | 6 and `make_trend_table.py` |
| Table 3 (models) | 7 and 7.1 |
| Figure 7 (errors, importance) | 7.2 |
| Poster charts | `make_poster_figures.py` |

Figure 2 (pipeline) and Table 1 (related work) are written directly in `report/main.tex`. Every number in the text is stored in `results/results.json`.

## Reproducibility

Seeds: 42 for the bootstrap and permutation test, 0–4 for the repeated splits. The report uses the versions in `requirements.txt`. Other scikit-learn versions build the grouped splits differently: with scikit-learn 1.6.1 the macro-F1 values moved by about 0.01, within one standard deviation. To get exactly the numbers in the report, install the listed versions (Python 3.13).
