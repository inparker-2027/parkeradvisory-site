import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle
import sys, os

out = sys.argv[1]
os.makedirs(out, exist_ok=True)
for w in ("400", "500", "600"):
    fm.fontManager.addfont(f"/home/claude/fonts/IBMPlexSans-{w}.ttf")
plt.rcParams.update({
    "font.family": "IBM Plex Sans", "font.size": 13, "axes.edgecolor": "#B9C1C7",
    "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
    "xtick.color": "#3A4650", "ytick.color": "#3A4650", "axes.labelcolor": "#3A4650",
})
NAVY, BRASS, INK, GREY, LIGHT, BG = "#1D6664", "#9A6B25", "#13212A", "#5F6B70", "#C9D3D1", "#FFFFFF"


def frame(fig, title, sub, source):
    import textwrap
    W, H = fig.get_size_inches()
    fig.patch.set_facecolor(BG)
    y = lambda inch: inch / H
    fig.add_artist(plt.Line2D([0.04, 0.12], [y(H - 0.08)] * 2, color=INK, lw=4, transform=fig.transFigure))
    fig.text(0.04, y(H - 0.47), title, fontsize=17, weight=600, color=INK, va="bottom")
    fig.text(0.04, y(H - 0.72), sub, fontsize=11.5, color=GREY, va="bottom")
    fig.text(0.04, y(0.08), "\n".join(textwrap.wrap(source, 92)), fontsize=8.5, color=GREY, va="bottom", linespacing=1.3)


def axes(fig, left, width, top_in=1.0, bottom_in=1.12):
    W, H = fig.get_size_inches()
    return fig.add_axes([left, bottom_in / H, width, (H - top_in - bottom_in) / H])


def save(fig, name):
    fig.savefig(f"{out}/{name}", dpi=200, facecolor=BG)
    plt.close(fig)


# 1. Nickel ore quota
fig = plt.figure(figsize=(6, 4.2))
frame(fig, "Indonesia plans a smaller nickel ore quota", "Nickel ore mining quota (RKAB), million wet tonnes",
      "Sources: S&P Global (Jan 2026); APNI via SMM (Dec 2026); ESDM via SMM (1 Dec 2026). 2027 is a planned range.")
ax = axes(fig, 0.08, 0.88)
ax.bar([0, 1], [379, 372], width=0.56, color=[LIGHT, NAVY])
ax.bar([2], [250], width=0.56, color="none", edgecolor=BRASS, hatch="///", lw=1.4)
ax.bar([2], [225], width=0.56, color=BRASS)
for x, t in [(0, "379"), (1, "372"), (2, "225-250")]:
    ax.text(x, {0: 379, 1: 372, 2: 250}[x] + 10, t, ha="center", fontsize=13, weight=500, color=INK)
ax.plot([0.72, 1.28], [265, 265], color="white", lw=1.4, ls=(0, (3, 2)))
ax.text(1, 238, "initial target\n260-270", fontsize=9.5, color="white", ha="center", va="top")
ax.set_xticks([0, 1, 2], ["2025", "2026\napproved", "2027\nplanned"])
ax.set_ylim(0, 430); ax.set_yticks([0, 100, 200, 300, 400])
ax.yaxis.grid(True, color="#E4E8EA", lw=0.8); ax.set_axisbelow(True); ax.tick_params(length=0)
save(fig, "cm-dec2026-nickel-quota.png")

# 2. Imports and price gap
fig = plt.figure(figsize=(6, 4.2))
frame(fig, "Ore imports rise as Jakarta targets a higher price", "Ore imports, Jan-Oct (million tonnes)        LME nickel, $ per tonne",
      "Sources: BPS via Mysteel (11 Dec 2026); Crux Investor, Climate Home News. 2025 import figure derived from reported 51.2% rise.")
a1 = axes(fig, 0.08, 0.36)
a1.bar([0, 1], [18.85 / 1.5122, 18.85], width=0.6, color=[LIGHT, NAVY])
a1.text(0, 18.85 / 1.5122 + 0.6, "12.5", ha="center", weight=500)
a1.text(1, 18.85 + 0.6, "18.9", ha="center", weight=500)
a1.text(1, 9, "~97% from\nPhilippines", ha="center", color="white", fontsize=9.5)
a1.set_xticks([0, 1], ["2025", "2026"]); a1.set_ylim(0, 23); a1.set_yticks([0, 10, 20])
a1.yaxis.grid(True, color="#E4E8EA", lw=0.8); a1.set_axisbelow(True); a1.tick_params(length=0)
a2 = axes(fig, 0.56, 0.40)
a2.add_patch(Rectangle((-0.5, 18000), 3.5, 1000, color=BRASS, alpha=0.25, lw=0))
a2.text(2.25, 17300, "Jakarta's\ntarget band\n$18,000-\n19,000", ha="center", va="top", fontsize=9.5, color=BRASS, weight=500)
a2.bar([0, 1], [20000, 15336], width=0.55, color=[LIGHT, NAVY])
a2.text(0, 20250, "~20,000", ha="center", weight=500)
a2.text(1, 15586, "15,336", ha="center", weight=500)
a2.set_xticks([0, 1], ["May 2026\npeak", "8 Dec\nclose"]); a2.set_xlim(-0.5, 3.0)
a2.set_ylim(0, 22500); a2.set_yticks([0, 10000, 20000], ["0", "10k", "20k"])
a2.yaxis.grid(True, color="#E4E8EA", lw=0.8); a2.set_axisbelow(True); a2.tick_params(length=0)
save(fig, "cm-dec2026-nickel-imports-price.png")

# 3. Cali Fund (log scale)
fig = plt.figure(figsize=(6, 3.8))
frame(fig, "Cali Fund pledges are far below its payout level", "US dollars, log scale. Pledges are about 14,000 times short of the payout level",
      "Source: Carbon Brief, COP17 key outcomes (31 Oct 2026). The $20bn figure is an annual pledge; the others are totals.")
ax = axes(fig, 0.37, 0.56, bottom_in=0.85)
labels = ["Cali Fund pledges,\nclose of COP17", "Level that unlocks\nexceptional payouts", "Annual nature finance\npledged for 2025 (missed)"]
vals = [10565, 150e6, 20e9]
ax.barh([2, 1, 0], vals, color=[BRASS, LIGHT, NAVY], height=0.56)
ax.set_xscale("log"); ax.set_xlim(1e3, 1e12)
ax.set_yticks([2, 1, 0], labels, fontsize=11.5)
for y, v, t in [(2, 10565, "$10,565"), (1, 150e6, "$150m"), (0, 20e9, "$20bn")]:
    ax.text(v * 1.6, y, t, va="center", weight=600, color=INK)
ax.set_xticks([1e3, 1e5, 1e7, 1e9, 1e11], ["$1k", "$100k", "$10m", "$1bn", "$100bn"], fontsize=11)
ax.xaxis.grid(True, color="#E4E8EA", lw=0.8); ax.set_axisbelow(True); ax.tick_params(length=0)
save(fig, "cm-dec2026-cali-fund.png")

# 4. GBF targets
fig = plt.figure(figsize=(6, 2.4))
frame(fig, "Off track on 22 of 23 targets", "Kunming-Montreal Global Biodiversity Framework, first global review",
      "Source: CBD global review, as reported by Carbon Brief (31 Oct 2026).")
ax = axes(fig, 0.04, 0.92, top_in=1.0, bottom_in=0.45); ax.axis("off")
ax.set_xlim(0, 23 * 1.12); ax.set_ylim(0, 1.6)
for i in range(23):
    c = BRASS if i < 22 else LIGHT
    ax.add_patch(Rectangle((i * 1.12, 0.35), 1, 1, color=c, lw=0))
ax.text(0, 0.0, "Off track", color=BRASS, weight=600, fontsize=11.5)
ax.text(23 * 1.12 - 0.12, 0.0, "Remaining target", color=GREY, weight=600, fontsize=11.5, ha="right")
save(fig, "cm-dec2026-gbf-targets.png")
print("done")

# Share cards
from PIL import Image, ImageDraw, ImageFont
F = lambda w, s: ImageFont.truetype(f"/home/claude/fonts/IBMPlexSans-{w}.ttf", s)
def card(path, W, H, lines, foot, y0=110):
    im = Image.new("RGB", (W, H), INK); d = ImageDraw.Draw(im)
    d.rectangle([60, 60, 180, 68], fill=BRASS)
    y = y0
    for txt, w, size, col in lines:
        for ln in txt.split("\n"):
            d.text((60, y), ln, font=F(w, size), fill=col); y += int(size * 1.22)
        y += int(size * 0.35)
    d.text((60, H - 90), foot, font=F("500", 26), fill="#C9D1D6")
    im.save(path)
card(f"{out}/cm-dec2026-share.png", 1200, 630, [
    ("COMMON MEASURE  ·  DECEMBER 2026", "500", 26, "#D4A35A"),
    ("The year the agreements\ngot thinner", "600", 72, "#FFFFFF"),
    ("COP31, COP17, Indonesian nickel and the IFC rewrite:\nwhat changes for 2027 budgets and bids", "400", 32, "#DDE3E8")],
    "Parker Global Advisory  ·  parkeradvisory.org")
card(f"{out}/cm-dec2026-stat-cali.png", 1080, 1350, [
    ("IN ONE NUMBER", "500", 30, "#D4A35A"),
    ("$10,565", "600", 190, "#FFFFFF"),
    ("pledged to the UN's Cali Fund\nby the close of COP17.", "500", 54, "#FFFFFF"),
    ("Payouts start at $150m.\nNo large company has paid in.", "400", 46, "#DDE3E8"),
    ("Source: Carbon Brief, 31 Oct 2026", "400", 28, "#AEB8C1")],
    "Common Measure  ·  parkeradvisory.org", y0=300)
print("cards")

# Humanitarian appeals
fig = plt.figure(figsize=(6, 3.9))
frame(fig, "UN appeals grow while funding lags", "UN humanitarian appeals, $bn",
      "Sources: Norwegian Refugee Council (2026 appeal); AFP (about 45% funded, Dec 2026); AP (2027 appeal, 7 Dec 2026).")
ax = axes(fig, 0.08, 0.88)
ax.bar([0], [33], width=0.5, color=LIGHT); ax.bar([0], [33 * 0.45], width=0.5, color=NAVY)
ax.bar([1], [37], width=0.5, color=BRASS)
ax.text(0, 34, "$33bn", ha="center", weight=600); ax.text(1, 38, "$37bn", ha="center", weight=600)
ax.text(0, 33 * 0.45 / 2, "about 45%\nfunded by\nearly Dec", ha="center", va="center", color="white", fontsize=10)
ax.set_xticks([0, 1], ["2026 appeal", "2027 appeal"]); ax.set_ylim(0, 42); ax.set_yticks([0, 10, 20, 30, 40])
ax.yaxis.grid(True, color="#E4E8EA", lw=0.8); ax.set_axisbelow(True); ax.tick_params(length=0)
save(fig, "cm-dec2026-humanitarian.png")

# Animated ODA change (GIF for email, MP4 for web, PNG poster)
import io, subprocess, os as _os
vals = [-8.5, -23.3, -6.9]; labs = ["2024", "2025", "2026\nprojected"]
frames = []
N, HOLD = 26, 30
for i in range(N + HOLD):
    t = min(1, i / N); t = 1 - (1 - t) ** 3
    fig = plt.figure(figsize=(6, 3.9))
    frame(fig, "Aid's steepest fall on record", "Annual change in net official development assistance, OECD donors, %",
          "Source: OECD, ODA Projections for 2026 and the Near Term (19 June 2026). 2026 is a projection.")
    ax = axes(fig, 0.1, 0.86)
    cols = [LIGHT, BRASS, "none"]
    for k, v in enumerate(vals):
        ax.bar([k], [v * t], width=0.55, color=cols[k], edgecolor=BRASS if k == 2 else "none", hatch="///" if k == 2 else None, lw=1.2)
        if t > 0.6:
            ax.text(k, v * t - 1.4, f"{v:+.1f}%".replace("+-", "-"), ha="center", va="top", weight=600, color=INK, alpha=min(1, (t - 0.6) / 0.4))
    ax.axhline(0, color=INK, lw=1)
    ax.set_ylim(-28, 2); ax.set_xticks([0, 1, 2], labs); ax.set_yticks([0, -10, -20])
    ax.yaxis.grid(True, color="#E4E8EA", lw=0.8); ax.set_axisbelow(True); ax.tick_params(length=0)
    ax.spines["bottom"].set_visible(False)
    buf = io.BytesIO(); fig.savefig(buf, dpi=100, facecolor=BG); plt.close(fig); buf.seek(0)
    frames.append(Image.open(buf).convert("RGB"))
frames[-1].save(f"{out}/cm-dec2026-oda.png")
pal = [f.quantize(colors=64, method=Image.Quantize.MEDIANCUT) for f in frames]
pal[0].save(f"{out}/cm-dec2026-oda.gif", save_all=True, append_images=pal[1:], duration=[50] * N + [3000] + [50] * (HOLD - 1), loop=0, optimize=False)
tmp = "/tmp/odaframes"; _os.makedirs(tmp, exist_ok=True)
for i, f in enumerate(frames): f.save(f"{tmp}/f{i:03d}.png")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "20", "-i", f"{tmp}/f%03d.png", "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-movflags", "+faststart", f"{out}/cm-dec2026-oda.mp4"], check=True)
print("anim")
