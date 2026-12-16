"""Build the appendix table of the report from results/year_trend.csv."""
import pandas as pd
d = pd.read_csv("results/year_trend.csv").sort_values("OR")
rows = [f"{r.colour} & {r.share_2012:.1%} & {r.OR:.2f} ({r.lo:.2f}--{r.hi:.2f}) & {r.OR_adjusted:.2f} & {r.phi:.1f} & {'$<$0.001' if r.p_naive_holm < .001 else f'{r.p_naive_holm:.3f}'} & {r.p_holm:.3f}\\\\".replace("%", "\\%") for r in d.itertuples()]
open("report/trend_table.tex", "w").write(r"""\begin{table}[!h]
\centering\footnotesize
\caption{Logistic regression of colour share on catalogue year, 2010--2017, $n=21{,}328$. OR is the odds ratio per year with a 95\% quasi-binomial interval; the adjusted OR controls for article type and gender; $\hat\varphi$ is the over-dispersion. Both p-values are Holm-corrected.}
\begin{tabular}{@{}lcccccc@{}}
\toprule
Colour & Share in 2012 & OR (95\% interval) & Adjusted OR & $\hat\varphi$ & $p$ naive & $p$ quasi-binomial\\
\midrule
""" + "\n".join(rows) + "\n\\bottomrule\n\\end{tabular}\n\\end{table}\n")
print((d.p_naive_holm < .05).sum(), d.phi.median())
