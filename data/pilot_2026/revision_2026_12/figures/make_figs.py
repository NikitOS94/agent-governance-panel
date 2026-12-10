"""Figures for 'Seats and interfaces' (revision of December 2026).

Figure 1: permission by platform and role (heatmap, verified pilot data).
Figure 2: dated sequence of rule-making for agents, by source of the rule.

Usage: python3 make_figs.py ../data/consensus_revised_2026-12.csv
"""
import csv
import sys
from datetime import date

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Rectangle

for f in ["regular", "bold", "italic"]:
    font_manager.fontManager.addfont(
        f"/usr/share/texmf/fonts/opentype/public/tex-gyre/texgyrepagella-{f}.otf")
plt.rcParams.update({
    "font.family": "TeX Gyre Pagella", "font.size": 8,
    "pdf.fonttype": 42, "axes.linewidth": 0.6,
})
INK, MUTED, RULE = "#222222", "#666666", "#bbbbbb"

# ---------------- Figure 1 ----------------
ORDER = ["Amazon", "eBay", "Etsy", "Walmart", "Shopify", "Booking.com",
         "Reddit", "LinkedIn", "Meta", "X", "TikTok",
         "YouTube", "Spotify", "Deezer", "Substack", "The Guardian",
         "Financial Times", "BBC", "Cloudflare", "Google Search"]
GROUPS = [("Commerce", 0, 6), ("Social", 6, 11), ("Media and content", 11, 18),
          ("Context", 18, 20)]
ROLES = [("proxy", "Proxy"), ("overlay", "Overlay"),
         ("synthetic_participant", "Synthetic\nparticipant"),
         ("substitute", "Substitute")]
REVISED = {("Walmart", "proxy"), ("X", "overlay"), ("eBay", "synthetic_participant"), ("TikTok", "proxy"), ("TikTok", "substitute"),
           ("The Guardian", "proxy"), ("Meta", "overlay"), ("Etsy", "substitute"), ("Substack", "substitute")}
STYLE = {  # fill, label, label colour
    "block": ("#c9372c", "Block", "white"),
    "tolerate": ("#f0a08c", "Tolerate", INK),
    "admit_on_terms": ("#86b6ee", "Admit", INK),
    "open": ("#2366c2", "Open", "white"),
    "unclear": ("#efefef", "unclear", MUTED),
    "na": ("white", "n.a.", MUTED),
}


def fig1(path, out):
    cells = {(r["platform"], r["role"]): r["permission"] for r in csv.DictReader(open(path))}
    assert len(cells) == 80 and {p for p, _ in cells} == set(ORDER)
    cw, ch, gap = 1.0, 0.42, 0.04
    fig, ax = plt.subplots(figsize=(6.3, 6.4))
    for i, p in enumerate(ORDER):
        y = -i * ch
        ax.text(-0.12, y + ch / 2, p, ha="right", va="center", color=INK, fontsize=8)
        for j, (role, _) in enumerate(ROLES):
            code = cells[(p, role)]
            fill, lab, tc = STYLE[code]
            ax.add_patch(Rectangle((j * cw + gap, y + gap), cw - 2 * gap, ch - 2 * gap,
                                   facecolor=fill, edgecolor=RULE if code == "na" else "none",
                                   linewidth=0.5))
            mark = "†" if (p, role) in REVISED else ""
            ax.text(j * cw + cw / 2, y + ch / 2, lab + mark, ha="center", va="center",
                    color=tc, fontsize=7.3,
                    style="italic" if code in ("unclear", "na") else "normal")
    for j, (_, name) in enumerate(ROLES):
        ax.text(j * cw + cw / 2, ch + 0.08, name, ha="center", va="bottom",
                color=INK, fontsize=8.5, fontweight="bold")
    for name, a, b in GROUPS:
        y0, y1 = -(a) * ch + ch, -(b - 1) * ch
        ax.plot([-2.05, -2.05], [y1 + 0.05, y0 - 0.05], color=MUTED, lw=0.6)
        ax.text(-2.15, (y0 + y1) / 2, name, ha="right", va="center", color=MUTED,
                fontsize=7.5, rotation=90)
        if a:
            ax.plot([-2.0, 4 * cw], [y0, y0], color=RULE, lw=0.5)
    ax.set_xlim(-2.6, 4 * cw + 0.02)
    ax.set_ylim(-(len(ORDER) - 1) * ch - 0.05, ch + 0.55)
    ax.axis("off")
    fig.savefig(out, bbox_inches="tight", pad_inches=0.02)
    fig.savefig(out.replace(".pdf", ".png"), dpi=200, bbox_inches="tight", pad_inches=0.02)


# ---------------- Figure 2 ----------------
LANES = [
    "Licensing and\nrobots.txt blocks",
    "Platform terms\nwritten for agents",
    "Platform apps\ninside assistants",
    "Infrastructure\nand protocols",
    "Courts",
    "Regulators",
]
# (lane, date, label, label position: +1 above, -1 below)
EVENTS = [
    (0, date(2023, 10, 5), "BBC blocks\nAI crawlers", 3),
    (0, date(2024, 4, 29), "FT licence\nto OpenAI", -2),
    (0, date(2024, 5, 16), "Reddit licence\nto OpenAI", 3),
    (0, date(2024, 7, 24), "Reddit blocks\nnon-paying engines", -3),
    (1, date(2025, 8, 25), "Booking.com\nAI-assistant clause", 1),
    (1, date(2026, 2, 20), "eBay bars\nbuy-for-me agents", -1),
    (1, date(2026, 8, 14), "Amazon\nagent terms", 1),
    (1, date(2026, 10, 21), "Walmart agent gateway\nand agent terms", -3),
    (2, date(2025, 10, 6), "Spotify, Booking.com\napps in ChatGPT", 1),
    (2, date(2026, 3, 23), "Walmart app\nin ChatGPT", -1),
    (2, date(2026, 5, 5), "Etsy app\nin ChatGPT", 1),
    (3, date(2025, 7, 1), "Cloudflare default\nAI-crawler block", -2),
    (3, date(2025, 8, 28), "Cloudflare\nsigned agents", 1),
    (3, date(2026, 1, 11), "Universal Commerce\nProtocol", -3),
    (3, date(2026, 7, 1), "Signed agents in\nverified-bot framework", 1),
    (4, date(2026, 3, 9), "Injunction against\nPerplexity (Comet)", 1),
    (4, date(2026, 8, 4), "Ninth Circuit\nvacates", -1),
    (4, date(2026, 9, 10), "Rehearing en banc\ndenied", 3),
    (5, date(2025, 10, 10), "CMA designates\nGoogle (SMS)", 1),
    (5, date(2025, 12, 4), "Commission opens\nWhatsApp case", -1),
    (5, date(2026, 6, 3), "CMA conduct\nrequirement", 1),
    (5, date(2026, 6, 9), "Commission\ninterim measures", -3),
]


def fig2(out):
    import matplotlib.dates as mdates
    fig, ax = plt.subplots(figsize=(6.5, 5.2))
    step = 1.0
    for k, lane in enumerate(LANES):
        y = -k * step
        ax.plot([date(2023, 8, 1), date(2026, 12, 31)], [y, y], color=RULE, lw=0.6, zorder=1)
        ax.text(date(2023, 6, 20), y, lane, ha="right", va="center", fontsize=8.4, color=INK)
    for lane, d, lab, pos in EVENTS:
        y = -lane * step
        ax.plot([d], [y], marker="o", ms=4.2, color="#2366c2", mec="white", mew=0.8, zorder=3)
        ha = {-2: "right", -3: "left", 3: "left"}.get(pos, "center")
        dx = {"right": 6, "left": -6, "center": 0}[ha]
        from datetime import timedelta
        up = pos > 0
        ax.text(d + timedelta(days=dx), y + (0.13 if up else -0.13), lab, ha=ha,
                va="bottom" if up else "top",
                fontsize=7.3, color=INK, linespacing=1.05, zorder=4,
                bbox=dict(facecolor="white", edgecolor="none", pad=0.4))
    ax.axvline(date(2026, 10, 18), color=MUTED, lw=0.6, ls=(0, (2, 2)), zorder=0)
    ax.text(date(2026, 10, 25), 0.62, "coding\ndate", fontsize=6.4, color=MUTED, va="top")
    ax.set_xlim(date(2023, 8, 1), date(2027, 3, 20))
    ax.set_ylim(-(len(LANES) - 1) * step - 0.6, 0.7)
    ax.xaxis.set_major_locator(mdates.MonthLocator(bymonth=[1, 7]))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
    ax.tick_params(axis="x", labelsize=7.2, colors=MUTED, length=2)
    ax.set_yticks([])
    for s in ["left", "right", "top"]:
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(RULE)
    fig.savefig(out, bbox_inches="tight", pad_inches=0.02)
    fig.savefig(out.replace(".pdf", ".png"), dpi=200, bbox_inches="tight", pad_inches=0.02)


if __name__ == "__main__":
    fig1(sys.argv[1], "fig1_permission_map.pdf")
    fig2("fig2_rulemaking_timeline.pdf")
