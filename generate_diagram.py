"""Run once to produce assets/workflow_diagram.png"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

fig, ax = plt.subplots(figsize=(5, 13))
ax.set_xlim(0, 10)
ax.set_ylim(0, 26)
ax.axis("off")
fig.patch.set_facecolor("#0f172a")

def box(ax, x, y, w, h, label, sublabel, color, text_color="#f8fafc", sublabel_color="#94a3b8"):
    pad = 0.18
    rect = FancyBboxPatch(
        (x - w / 2, y - h / 2), w, h,
        boxstyle=f"round,pad={pad}",
        facecolor=color, edgecolor="#334155", linewidth=1.2,
        zorder=3,
    )
    ax.add_patch(rect)
    ax.text(x, y + 0.22, label, ha="center", va="center",
            fontsize=8.5, fontweight="bold", color=text_color, zorder=4)
    if sublabel:
        ax.text(x, y - 0.35, sublabel, ha="center", va="center",
                fontsize=6.5, color=sublabel_color, zorder=4, style="italic")

def arrow(ax, x, y_start, y_end, color="#475569"):
    ax.annotate(
        "", xy=(x, y_end + 0.02), xytext=(x, y_start - 0.02),
        arrowprops=dict(
            arrowstyle="-|>",
            color=color, lw=1.4,
            mutation_scale=14,
        ),
        zorder=2,
    )

def side_label(ax, x, y, text, color):
    ax.text(x, y, text, ha="left", va="center",
            fontsize=6, color=color, zorder=4,
            bbox=dict(boxstyle="round,pad=0.3", facecolor=color + "22",
                      edgecolor=color + "66", linewidth=0.8))

CX = 5
COLORS = {
    "input":    "#1e3a5f",
    "stop":     "#7f1d1d",
    "proceed":  "#14532d",
    "agent":    "#1e3a5f",
    "runner":   "#1e293b",
    "output":   "#0c1a2e",
    "final":    "#312e81",
}

steps = [
    (24.0, "Bad Experiment Idea",         "Multiple variables changed",           COLORS["input"],   None),
    (21.2, "Protocol Controller Agent",   "Checks experimental validity",         COLORS["stop"],    ("STOP", "#dc2626")),
    (18.4, "Corrected Experiment",        "One variable: anxiety framing",        COLORS["proceed"], ("FIXED", "#16a34a")),
    (15.6, "Variation Agent",             "Creates base + variant prompts",       COLORS["agent"],   None),
    (12.8, "Model Runner",                "Cached outputs (2 models x 2)",        COLORS["runner"],  None),
    (10.0, "Evaluator Agent",             "Scores against rubric + ground truth", COLORS["agent"],   None),
    ( 7.2, "Findings & Safeguards Agent", "Structures final LLMathon summary",    COLORS["final"],   None),
    ( 4.4, "Final LLMathon Summary",      "One-sentence takeaway + safeguards",   COLORS["output"],  None),
]

for i, (y, label, sub, color, badge) in enumerate(steps):
    box(ax, CX, y, 7.2, 1.5, label, sub, color)
    if badge:
        btext, bcolor = badge
        ax.text(CX + 3.8, y + 0.3, btext, ha="center", va="center",
                fontsize=6.5, fontweight="bold", color=bcolor, zorder=5,
                bbox=dict(boxstyle="round,pad=0.25", facecolor=bcolor + "22",
                          edgecolor=bcolor, linewidth=0.9))

for i in range(len(steps) - 1):
    y_from = steps[i][0] - 0.75
    y_to   = steps[i + 1][0] + 0.75
    arrow(ax, CX, y_from, y_to, "#475569")

# Shared state label
ax.text(8.7, 14.2, "shared\nstate", ha="center", va="center",
        fontsize=6, color="#64748b", style="italic")
ax.annotate("", xy=(8.2, 5.0), xytext=(8.2, 24.8),
            arrowprops=dict(arrowstyle="-", color="#1e293b", lw=1.2, linestyle="dashed"),
            zorder=1)

ax.set_title(
    "Agentic LLMathon Workflow",
    color="#f8fafc", fontsize=11, fontweight="bold", pad=10,
)

import os
out_dir = os.path.join(os.path.dirname(__file__), "assets")
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "workflow_diagram.png")
fig.savefig(out_path, dpi=180, bbox_inches="tight", facecolor=fig.get_facecolor())
print(f"Saved: {out_path}")
