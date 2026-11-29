"""Paper figures from analyze2.py's summary.json.  Usage: python make_figures.py <run_dir>  -> <run_dir>/figures/
Static figures for print (PDF + PNG). Color = defense setting, fixed order in every figure; a legend is always shown;
error bars / whiskers are 95% bootstrap CIs."""
import json, os, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

RUN = sys.argv[1]; OUT = os.path.join(RUN, "figures"); os.makedirs(OUT, exist_ok=True)
S = json.load(open(os.path.join(RUN, "summary.json")))
SET = ["shared", "orgsalt", "salted", "nocache"]
NAME = {"shared": "Shared cache", "orgsalt": "Per-org salt", "salted": "Per-user salt", "nocache": "No prefix cache"}
COL = {"shared": "#257de0", "orgsalt": "#f47230", "salted": "#00b894", "nocache": "#f2a600"}   # validated categorical
MARK = {"shared": "o", "orgsalt": "s", "salted": "^", "nocache": "D"}                         # secondary encoding
LOADS = sorted({v["load"] for v in S.values()})
TXT, TXT2, GRID = "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({"font.size": 8, "axes.titlesize": 8.5, "axes.labelsize": 8, "xtick.labelsize": 7.5,
                     "ytick.labelsize": 7.5, "legend.fontsize": 7.5, "axes.edgecolor": TXT2, "axes.labelcolor": TXT,
                     "xtick.color": TXT2, "ytick.color": TXT2, "text.color": TXT, "font.family": "DejaVu Sans",
                     "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": GRID,
                     "grid.linewidth": 0.6, "axes.axisbelow": True, "savefig.dpi": 300})
E = lambda s, l: S[f"{s}-L{l}"]
LOADLBL = [f"{int(l*100)}%" for l in LOADS]


def save(fig, name):
    fig.savefig(os.path.join(OUT, name + ".pdf"), bbox_inches="tight")
    fig.savefig(os.path.join(OUT, name + ".png"), bbox_inches="tight")
    plt.close(fig)


def chance(ax, y=0.5):
    ax.axhline(y, color=TXT2, lw=0.8, ls=(0, (3, 2)), zorder=1)


def legend(fig, ncol=4, y=1.04):
    h = [plt.Line2D([], [], color=COL[s], marker=MARK[s], lw=2, ms=5, label=NAME[s]) for s in SET]
    fig.legend(handles=h, loc="upper center", ncol=ncol, frameon=False, bbox_to_anchor=(0.5, y))


# ---- Fig 1: host attacker vs load (rows: attribution method; cols: question)
def fig_host():
    meth = [("page overlap", "Agreed attribution (1/k)"), ("page overlap, bg-subtracted", "+ background subtraction")]
    fig, axes = plt.subplots(2, 3, figsize=(7.0, 4.0), sharex=True)
    for r, (m, mlab) in enumerate(meth):
        for c, task in enumerate(["same-user", "same-app", "next-turn"]):
            ax = axes[r, c]
            for s in SET:
                h = [E(s, l)["host_merge1"] for l in LOADS]
                if task == "next-turn":
                    y = [x["next-turn"][f"{m} acc"] for x in h]; lo = hi = None
                else:
                    y = [x[task][m]["auc"] for x in h]
                    lo = [x[task][m]["auc"] - x[task][m]["ci95"][0] for x in h]
                    hi = [x[task][m]["ci95"][1] - x[task][m]["auc"] for x in h]
                ax.errorbar(range(len(LOADS)), y, yerr=None if lo is None else [lo, hi], color=COL[s], marker=MARK[s],
                            ms=5, lw=2, capsize=2, elinewidth=1, mec="white", mew=1, zorder=3)
            if task == "next-turn":
                ch = np.mean([[E(s, l)["host_merge1"]["next-turn"]["chance"] for s in SET] for l in LOADS], axis=1)
                ax.plot(range(len(LOADS)), ch, color=TXT2, lw=0.8, ls=(0, (3, 2)))
                ax.set_ylim(0, 1.02); ax.set_ylabel("Top-1 accuracy" if c == 2 else "")
            else:
                chance(ax); ax.set_ylim(0.4, 1.02)
            ax.set_xticks(range(len(LOADS))); ax.set_xticklabels(LOADLBL)
            if r == 0:
                ax.set_title({"same-user": "Same user? (AUROC)", "same-app": "Same app, different users? (AUROC)",
                              "next-turn": "Previous turn (top-1 accuracy)"}[task])
            if r == 1:
                ax.set_xlabel("Load (fraction of capacity)")
        axes[r, 0].set_ylabel(f"{mlab}\nAUROC")
    legend(fig); fig.tight_layout(); save(fig, "fig1_host")


# ---- Fig 2: other-user probe (cols: load; groups: attacker)
def fig_probe():
    fig, axes = plt.subplots(1, len(LOADS), figsize=(7.0, 2.3), sharey=True)
    w = 0.19
    for ax, l, ll in zip(axes, LOADS, LOADLBL):
        for k, s in enumerate(SET):
            p = E(s, l)["probe"]
            for g, at in enumerate(["same_org", "cross_org"]):
                d = p[at]["raw TTFT"]; x = g + (k - 1.5) * (w + 0.02)
                ax.bar(x, d["auc"], w, color=COL[s], edgecolor="white", linewidth=1, zorder=3)
                ax.errorbar(x, d["auc"], yerr=[[d["auc"] - d["ci95"][0]], [d["ci95"][1] - d["auc"]]], color=TXT, lw=0.8,
                            capsize=1.5, zorder=4)
        chance(ax); ax.set_ylim(0, 1.05); ax.set_xticks([0, 1]); ax.set_xticklabels(["Same-org\nattacker", "Cross-org\nattacker"])
        ax.set_title(f"Load {ll}"); ax.grid(axis="x", visible=False)
    axes[0].set_ylabel("Cache-hit probe AUROC\n(time to first token)")
    legend(fig, y=1.12); fig.tight_layout(); save(fig, "fig2_probe")


# ---- Fig 3: network attacker, app classification, unpadded vs padded
def fig_network():
    fig, axes = plt.subplots(1, len(LOADS), figsize=(7.0, 2.3), sharey=True)
    w = 0.36
    for ax, l, ll in zip(axes, LOADS, LOADLBL):
        for k, s in enumerate(SET):
            n = E(s, l)["network"]
            ax.bar(k - w / 2 - 0.01, n["unpadded"]["app (macro OvR)"], w, color=COL[s], edgecolor="white", lw=1, zorder=3)
            ax.bar(k + w / 2 + 0.01, n["padded"]["app (macro OvR)"], w, color="white", edgecolor=COL[s], hatch="////",
                   lw=1.2, zorder=3)
        chance(ax); ax.set_ylim(0.4, 0.8); ax.set_xticks(range(4))
        ax.set_xticklabels(["Shared", "Per-org\nsalt", "Per-user\nsalt", "No\ncache"]); ax.set_title(f"Load {ll}")
        ax.grid(axis="x", visible=False)
    axes[0].set_ylabel("App classification AUROC\n(macro one-vs-rest)")
    h = [plt.Rectangle((0, 0), 1, 1, color=TXT2, label="Unpadded"),
         plt.Rectangle((0, 0), 1, 1, facecolor="white", edgecolor=TXT2, hatch="////", label="Padded (Unif 0-48 B per event)")]
    fig.legend(handles=h, loc="upper center", ncol=2, frameon=False, bbox_to_anchor=(0.5, 1.12))
    fig.tight_layout(); save(fig, "fig3_network")


# ---- Fig 4: cost (two separate panels, no dual axis)
def fig_cost():
    fig, axes = plt.subplots(1, 2, figsize=(7.0, 2.3))
    base = {l: E("shared", l)["cost"]["uncached prompt tokens"] for l in LOADS}
    for s in SET:
        y1 = [E(s, l)["cost"]["uncached prompt tokens"] / base[l] for l in LOADS]
        y2 = [E(s, l)["cost"]["TTFT p90 s"] for l in LOADS]
        for ax, y in zip(axes, (y1, y2)):
            ax.plot(range(len(LOADS)), y, color=COL[s], marker=MARK[s], ms=5, lw=2, mec="white", mew=1, zorder=3)
    axes[0].set_ylabel("Prompt tokens recomputed\n(× shared cache)"); axes[0].set_ylim(0, None)
    axes[1].set_ylabel("Time to first token, p90 (s)"); axes[1].set_ylim(0, None)
    for ax in axes:
        ax.set_xticks(range(len(LOADS))); ax.set_xticklabels(LOADLBL); ax.set_xlabel("Load (fraction of capacity)")
    legend(fig, y=1.10); fig.tight_layout(); save(fig, "fig4_cost")


# ---- Fig 5: every attacker x every defense at one load (sequential single hue; values printed)
def fig_matrix(load=0.5):
    rows = [("Host: same user", lambda e: e["host_merge1"]["same-user"]["page overlap, bg-subtracted"]["auc"]),
            ("Host: same app", lambda e: e["host_merge1"]["same-app"]["page overlap, bg-subtracted"]["auc"]),
            ("Other user: same org", lambda e: e["probe"]["same_org"]["raw TTFT"]["auc"]),
            ("Other user: cross org", lambda e: e["probe"]["cross_org"]["raw TTFT"]["auc"]),
            ("Network: app", lambda e: e["network"]["unpadded"]["app (macro OvR)"]),
            ("Network: app, padded", lambda e: e["network"]["padded"]["app (macro OvR)"]),
            ("Network: long vs short", lambda e: e["network"]["padded"]["long vs short"]["auc"])]
    M = np.array([[f(E(s, load)) for s in SET] for _, f in rows])
    from matplotlib.colors import LinearSegmentedColormap
    cmap = LinearSegmentedColormap.from_list("seqblue", ["#f4f8fd", "#a9cbf2", "#257de0", "#0b3d78"])
    fig, ax = plt.subplots(figsize=(4.4, 3.0))
    im = ax.imshow(M, cmap=cmap, vmin=0.5, vmax=1.0, aspect="auto")
    for i in range(M.shape[0]):
        for j in range(M.shape[1]):
            ax.text(j, i, f"{M[i, j]:.2f}", ha="center", va="center", fontsize=7.5,
                    color="white" if M[i, j] > 0.78 else TXT)
    ax.set_xticks(range(4)); ax.set_xticklabels([NAME[s].replace(" ", "\n", 1) for s in SET])
    ax.set_yticks(range(len(rows))); ax.set_yticklabels([r for r, _ in rows])
    ax.grid(False); [sp.set_visible(False) for sp in ax.spines.values()]
    ax.set_xticks(np.arange(-.5, 4), minor=True); ax.set_yticks(np.arange(-.5, len(rows)), minor=True)
    ax.grid(which="minor", color="white", lw=2); ax.tick_params(which="both", length=0)
    cb = fig.colorbar(im, ax=ax, fraction=0.05, pad=0.03); cb.set_label("AUROC (0.5 = chance)"); cb.outline.set_visible(False)
    ax.set_title(f"Every attacker vs every defense, load {int(load*100)}%")
    fig.tight_layout(); save(fig, f"fig5_matrix_L{int(load*100)}")


fig_host(); fig_probe(); fig_network(); fig_cost(); fig_matrix(0.5)
print("figures ->", OUT, sorted(os.listdir(OUT)))
