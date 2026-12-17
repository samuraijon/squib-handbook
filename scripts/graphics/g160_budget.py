"""Bar chart of the 160 squib challenge budget (grouped)."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
G = [("Squibs (250)", 7500), ("Back plates (250)", 2500), ("Parkas (3)", 1200), ("Crew: 2nd technician", 1000),
     ("Firing system and cables", 900), ("Camera, lighting, sound", 500), ("Location, permits, travel", 500),
     ("Insurance", 500), ("Record application", 300), ("Blood, bags, tape, foam", 175), ("Contingency 10%", 1508)]
G = G[::-1]
fig, ax = plt.subplots(figsize=(8, 4.6), dpi=200)
cols = ["#c8cfdb" if n.startswith("Contingency") else "#8e5cf0" for n, _ in G]
cols[-1] = "#ff6fae"; cols[-2] = "#ff8a3d"
ax.barh([n for n, _ in G], [v for _, v in G], color=cols, height=.65)
for i, (n, v) in enumerate(G):
    ax.text(v + 80, i, f"€{v:,}", va="center", fontsize=9, color="#0e1d33")
ax.set_xlim(0, 8800); ax.set_xticks([])
for sp in ax.spines.values(): sp.set_visible(False)
ax.tick_params(axis="y", length=0, labelsize=9.5, colors="#0e1d33")
ax.set_title("About €16,600 in total. Squibs and plates are 60%.", loc="left", fontsize=11, color="#0e1d33", fontweight="bold")
plt.tight_layout(); plt.savefig("site/img/G160_budget.png", facecolor="white")
