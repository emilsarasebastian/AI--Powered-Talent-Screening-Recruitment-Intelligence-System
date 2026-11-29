"""Phase 10 - Report generation (CSV files + a chart)."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")   # no GUI needed, works on servers
import matplotlib.pyplot as plt
import pandas as pd


def save_reports(df: pd.DataFrame, out_dir) -> dict:
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    paths = {
        "ranking": out / "ranking_report.csv",
        "shortlisted": out / "shortlisted_candidates.csv",
        "rejected": out / "rejected_candidates.csv",
        "chart": out / "score_chart.png",
    }
    df.to_csv(paths["ranking"], index=False)
    df[df["Decision"] == "Shortlist"].to_csv(paths["shortlisted"], index=False)
    # "Review" candidates are kept in the ranking file; the rejected file holds clear rejects.
    df[df["Decision"] == "Reject"].to_csv(paths["rejected"], index=False)
    make_chart(df, paths["chart"])
    return {k: str(v) for k, v in paths.items()}


def make_chart(df: pd.DataFrame, path) -> None:
    colors = {"Shortlist": "#2e7d32", "Review": "#f9a825", "Reject": "#c62828"}
    data = df.iloc[::-1]    # best candidate on top
    fig, ax = plt.subplots(figsize=(9, 0.5 * len(data) + 1.5))
    ax.barh(data["Candidate"], data["Final Score"], color=[colors[d] for d in data["Decision"]])
    for y, v in enumerate(data["Final Score"]):
        ax.text(v + 0.8, y, f"{v:.1f}", va="center", fontsize=9)
    ax.set_xlim(0, 105)
    ax.set_xlabel("Final score (0-100)")
    ax.set_title("Resume ranking")
    handles = [plt.Rectangle((0, 0), 1, 1, color=c) for c in colors.values()]
    ax.legend(handles, colors.keys(), loc="lower right")
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def print_summary(df: pd.DataFrame) -> None:
    cols = ["Rank", "Candidate", "Skill Match %", "TF-IDF Similarity %", "Final Score", "Decision"]
    print(df[cols].to_string(index=False))
    counts = df["Decision"].value_counts()
    print("\nSummary:",
          " | ".join(f"{k}: {counts.get(k, 0)}" for k in ["Shortlist", "Review", "Reject"]))
