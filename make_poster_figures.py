"""Draw the three poster charts from results/results.json (run the notebook first)."""
import json, numpy as np, matplotlib.pyplot as plt
R = json.load(open("results/results.json"))
INK, MUTED, BLUE, GREY, ORANGE = "#1b1b1a", "#4c4b47", "#1f6fb2", "#9a9993", "#c8501e"
plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "text.color": INK, "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False, "savefig.dpi": 200})
def bars(labels, vals, errs, cols, size, name, xmax, line=None):
    fig, ax = plt.subplots(figsize=size); y = np.arange(len(vals))[::-1]
    ax.barh(y, vals, color=cols, height=.6, xerr=errs, error_kw=dict(ecolor=INK, lw=2))
    hi = [v+(e if np.isscalar(e) else 0) for v, e in zip(vals, errs if errs is not None and np.ndim(errs) == 1 else [0]*len(vals))]
    if errs is not None and np.ndim(errs) == 2: hi = [v+e for v, e in zip(vals, errs[1])]
    for i, v, h in zip(y, vals, hi): ax.text(h+.02*xmax, i, f"{v:.2f}", va="center", fontsize=25, fontweight="bold", zorder=5, bbox=dict(fc="white", ec="none", pad=4))
    ax.set_yticks(y, labels, fontsize=23); ax.tick_params(length=0); ax.set_xticks([]); ax.spines["bottom"].set_visible(False); ax.set_xlim(0, xmax)
    if line: ax.axvline(line, color=ORANGE, lw=3, ls="--"); ax.text(line+.008, len(vals)-.42, "meaningful from 0.10", color=MUTED, fontsize=20, va="bottom")
    fig.savefig(f"figures/{name}.png", bbox_inches="tight"); plt.close(fig)
a = {r["pair"].split(" x ")[0]: r for r in R["assoc"] if " x Season" in r["pair"]}; k = ["Colour", "Article type", "Year"]
v = [a[i]["V"] for i in k]; bars(["Base colour", "Article type", "Catalogue year"], v, np.array([[a[i]["V"]-a[i]["lo"] for i in k], [a[i]["hi"]-a[i]["V"] for i in k]]), [GREY, BLUE, BLUE], (14, 6.2), "poster_association", .68, .10)
m = R["ml"]; names = ["Majority class | none / year", "Decision tree | without year", "Year lookup rule | none / year", "Decision tree | with year"]
bars(["Always “Summer”", "Tree, product fields", "Year lookup only", "Tree, fields + year", "Same tree,\nunseen years"], [m[n]["macro_f1_mean"] for n in names]+[R["temporal"]["Decision tree | with year"]["macro_f1"]],
     [m[n]["macro_f1_std"] for n in names]+[0], [GREY, BLUE, GREY, BLUE, ORANGE], (7.6, 6.6), "poster_models", .8)
S = ["Spring", "Summer", "Fall", "Winter"]; Y = list(R["season_by_year"]); M = np.array([[R["season_by_year"][y][s] for y in Y] for s in S])
fig, ax = plt.subplots(figsize=(14, 6.6)); ax.imshow(M, cmap="Blues", vmin=0, vmax=1, aspect="auto")
for i in range(4):
    for j in range(len(Y)): ax.text(j, i, f"{M[i, j]:.0%}", ha="center", va="center", fontsize=23, color="white" if M[i, j] > .55 else INK, fontweight="bold" if M[i, j] > .5 else "normal")
ax.set_xticks(range(len(Y)), Y, fontsize=23); ax.set_yticks(range(4), S, fontsize=23); ax.tick_params(length=0)
ax.set_xticks(np.arange(-.5, len(Y)), minor=True); ax.set_yticks(np.arange(-.5, 4), minor=True); ax.grid(which="minor", color="white", lw=4); ax.tick_params(which="minor", length=0); ax.spines[:].set_visible(False)
fig.savefig("figures/poster_years.png", bbox_inches="tight"); plt.close(fig)
