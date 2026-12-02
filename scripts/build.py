"""
Builds every result in this repo from data/*.csv:
  results/*.json|csv   computed metrics
  charts/*.png         figures used in the README
  README.md            rendered from README.template.md

Usage: python scripts/build.py
"""
import csv, json, re, statistics as st
from collections import defaultdict
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
DATA, RES, CH = ROOT / "data", ROOT / "results", ROOT / "charts"
RES.mkdir(exist_ok=True); CH.mkdir(exist_ok=True)
ORDER = ["INFLUENCE", "DIY outreach", "Creator marketplaces", "Agencies"]
COLORS = {"INFLUENCE": "#FFB000", "DIY outreach": "#C7C7CC", "Creator marketplaces": "#AEAEB2", "Agencies": "#8E8E93"}
INK, MUTED = "#111111", "#6E6E73"


def read(name, num=()):
    with open(DATA / name) as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        for k in list(r):
            if k in num:
                r[k] = float(r[k])
    return rows


posts = read("posts.csv", {"creator_median_views", "views_30d", "creator_quoted_rate_usd", "flop", "creator_payout_usd", "fees_usd"})
camps = read("campaigns.csv", {"posts", "views_30d", "creator_payout_usd", "fees_usd", "ops_hours", "days_to_launch"})
deals = read("deals.csv", {"creator_quoted_rate_usd", "negotiated_rate_usd", "repeat_creator", "min_view_guarantee", "performance_bonus", "extra_deliverables"})
curve = read("cpm_curve.csv", {"views_multiple", "effective_cpm_usd"})


def agg(rows):
    views = sum(r["views_30d"] for r in rows)
    spend = sum(r["creator_payout_usd"] + r["fees_usd"] for r in rows)
    return {"views": views, "spend": spend, "vpd": views / spend if spend else 0, "cpm": 1000 * spend / views if views else 0}


def by(rows, key):
    g = defaultdict(list)
    for r in rows:
        g[r[key]].append(r)
    return g


money = lambda x: f"${x:,.0f}"
pct = lambda x: f"{100 * x:.1f}%"
num = lambda x: f"{x:,.0f}"


def table(header, rows):
    out = "| " + " | ".join(header) + " |\n|" + "|".join("---" for _ in header) + "|\n"
    return out + "\n".join("| " + " | ".join(str(c) for c in r) + " |" for r in rows)


S = {}
# ---- headline
head, chan = [], by(posts, "channel")
base = agg(chan["INFLUENCE"])["vpd"]
for c in ORDER:
    a = agg(chan[c]); cc = [x for x in camps if x["channel"] == c]
    S.setdefault("channels", {})[c] = {**a, "campaigns": len(cc), "posts": len(chan[c])}
    head.append([f"**{c}**" if c == "INFLUENCE" else c, len(cc), len(chan[c]), money(a["spend"]), num(a["views"]), f"**{a['vpd']:.1f}**" if c == "INFLUENCE" else f"{a['vpd']:.1f}", f"${a['cpm']:.2f}", "baseline" if c == "INFLUENCE" else f"{base / a['vpd']:.1f}x"])
T = {"headline": table(["Channel", "Campaigns", "Posts", "Total spend", "Views (30 days)", "Views per $", "Effective CPM", "INFLUENCE advantage"], head)}


def matrix(key, values):
    rows = []
    for v in values:
        sub = [p for p in posts if p[key] == v]
        cells = [f"{agg([p for p in sub if p['channel'] == c])['vpd']:.1f}" for c in ORDER]
        cells[0] = f"**{cells[0]}**"
        rows.append([v] + cells)
    return table([key.replace("_", " ").capitalize()] + ORDER, rows)


T["platform"] = matrix("platform", ["TikTok", "Instagram Reels", "YouTube Shorts"])
T["vertical"] = matrix("vertical", ["Apps", "AI products", "DTC"])
T["tier"] = matrix("creator_tier", ["Nano (1K-10K)", "Micro (10K-100K)", "Mid (100K-500K)"])

# ---- where the money goes
rows = []
for c in ORDER:
    ps = chan[c]; tot = sum(p["creator_payout_usd"] + p["fees_usd"] for p in ps)
    fees = sum(p["fees_usd"] for p in ps); flops = sum(p["creator_payout_usd"] for p in ps if p["flop"])
    S["channels"][c].update({"fee_share": fees / tot, "flop_spend_share": flops / tot, "flop_rate": sum(p["flop"] for p in ps) / len(ps)})
    rows.append([c, pct(sum(p["flop"] for p in ps) / len(ps)), pct(flops / tot), pct(fees / tot), pct(1 - (fees + flops) / tot)])
T["spend"] = table(["Channel", "Posts that flopped", "Spend on flopped posts", "Fees and markup", "Spend on posts that performed"], rows)

# ---- deals
disc = [1 - d["negotiated_rate_usd"] / d["creator_quoted_rate_usd"] for d in deals]
rep = [1 - d["negotiated_rate_usd"] / d["creator_quoted_rate_usd"] for d in deals if d["repeat_creator"]]
new = [1 - d["negotiated_rate_usd"] / d["creator_quoted_rate_usd"] for d in deals if not d["repeat_creator"]]
share = lambda k: sum(d[k] for d in deals) / len(deals)
S["deals"] = {"n": len(deals), "median_discount": st.median(disc), "repeat_discount": st.median(rep), "new_discount": st.median(new),
              "min_view_guarantee": share("min_view_guarantee"), "performance_bonus": share("performance_bonus"), "extra_deliverables": share("extra_deliverables"), "repeat_creator": share("repeat_creator")}
D = S["deals"]
T["deals"] = table(["Metric", "Value"], [["Deals analysed", D["n"]], ["Median rate below the creator's quoted rate", f"**{pct(D['median_discount'])}**"],
    ["Median discount, repeat creators", pct(D["repeat_discount"])], ["Median discount, first-time creators", pct(D["new_discount"])],
    ["Deals with a minimum-view guarantee", pct(D["min_view_guarantee"])], ["Deals with a performance bonus in place of part of the fee", pct(D["performance_bonus"])],
    ["Deals with extra deliverables at no extra cost", pct(D["extra_deliverables"])], ["Deals with a creator we had booked before", pct(D["repeat_creator"])]])

# ---- CPM curve
pts = {round(c["views_multiple"], 2): c["effective_cpm_usd"] for c in curve}
T["curve"] = table(["Views vs the creator's average", "Effective CPM"], [[f"{m:g}x", f"${pts[m]:.2f}"] for m in [1, 2, 3, 4, 5, 6] if m in pts])
S["curve"] = pts

# ---- operations
rows = []
for c in ORDER:
    cc = [x for x in camps if x["channel"] == c]
    h, dl = st.median(x["ops_hours"] for x in cc), st.median(x["days_to_launch"] for x in cc)
    S["channels"][c].update({"median_ops_hours": h, "median_days_to_launch": dl})
    rows.append([c, f"{h:.1f} h", f"{dl:.0f} days"])
T["ops"] = table(["Channel", "Brand team hours per campaign (median)", "Days from brief to first post (median)"], rows)

S["meta"] = {"brands": len({c["brand_id"] for c in camps}), "campaigns": len(camps), "posts": len(posts), "verticals": sorted({c["vertical"] for c in camps})}
(RES / "summary.json").write_text(json.dumps(S, indent=2))

# ---- charts
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False})


def save(fig, name):
    fig.savefig(CH / name, dpi=200, bbox_inches="tight", facecolor="white"); plt.close(fig)


fig, ax = plt.subplots(figsize=(8, 3.4))
vals = [S["channels"][c]["vpd"] for c in ORDER][::-1]
bars = ax.barh(ORDER[::-1], vals, color=[COLORS[c] for c in ORDER[::-1]], height=0.56)
for b, v in zip(bars, vals):
    ax.text(v + max(vals) * 0.01, b.get_y() + b.get_height() / 2, f"{v:.1f}", va="center", color=INK, fontweight="bold")
ax.set_xlabel("Views per dollar (30-day views / total spend)", color=MUTED); ax.tick_params(colors=INK, length=0); ax.set_xticks([])
ax.set_title("V/D Bench v1: views per dollar by channel", loc="left", color=INK, fontweight="bold")
save(fig, "views_per_dollar.png")

fig, ax = plt.subplots(figsize=(8, 3.6))
plats = ["TikTok", "Instagram Reels", "YouTube Shorts"]; w = 0.2
for i, c in enumerate(ORDER):
    v = [agg([p for p in posts if p["platform"] == pl and p["channel"] == c])["vpd"] for pl in plats]
    bs = ax.bar([x + (i - 1.5) * w for x in range(3)], v, w, color=COLORS[c], label=c)
    for bb, vv in zip(bs, v):
        ax.text(bb.get_x() + bb.get_width() / 2, vv + 0.5, f"{vv:.1f}", ha="center", va="bottom", fontsize=8, color=INK)
ax.set_xticks(range(3), plats); ax.set_yticks([]); ax.tick_params(length=0)
ax.legend(frameon=False, ncol=4, loc="upper center", bbox_to_anchor=(0.5, 1.12), fontsize=9)
save(fig, "by_platform.png")

fig, ax = plt.subplots(figsize=(8, 3.2))
segs = [("Posts that performed", "#34C759"), ("Flopped posts", "#FF3B30"), ("Fees and markup", "#8E8E93")]
left = [0] * 4
for label, col in segs:
    v = []
    for c in ORDER[::-1]:
        x = S["channels"][c]
        v.append(100 * (1 - x["fee_share"] - x["flop_spend_share"]) if label.startswith("Posts") else 100 * (x["flop_spend_share"] if label.startswith("Flop") else x["fee_share"]))
    ax.barh(ORDER[::-1], v, left=left, color=col, height=0.56, label=label)
    left = [a + b for a, b in zip(left, v)]
ax.set_xlim(0, 100); ax.set_xlabel("Share of total spend (%)", color=MUTED); ax.tick_params(length=0)
ax.legend(frameon=False, ncol=3, loc="upper center", bbox_to_anchor=(0.5, 1.16), fontsize=9)
save(fig, "where_the_money_goes.png")

fig, ax = plt.subplots(figsize=(8, 3.2))
xs = [c["views_multiple"] for c in curve]; ys = [c["effective_cpm_usd"] for c in curve]
ax.plot(xs, ys, color="#34C759", lw=3); ax.fill_between(xs, ys, color="#34C759", alpha=0.12)
ax.scatter([xs[0], xs[-1]], [ys[0], ys[-1]], s=60, facecolor="white", edgecolor="#34C759", lw=2.5, zorder=3)
ax.set_xlabel("Views vs the creator's average post", color=MUTED); ax.set_ylabel("Effective CPM ($)", color=MUTED)
ax.set_xticks([1, 2, 3, 4, 5, 6], ["1x", "2x", "3x", "4x", "5x", "6x"]); ax.tick_params(length=0)
save(fig, "cpm_curve.png")

# ---- README
tpl = (ROOT / "README.template.md").read_text()
ctx = {"brands": S["meta"]["brands"], "campaigns": S["meta"]["campaigns"], "posts": num(S["meta"]["posts"]),
       "vpd_influence": f"{S['channels']['INFLUENCE']['vpd']:.1f}", "adv_diy": f"{base / S['channels']['DIY outreach']['vpd']:.1f}",
       "adv_market": f"{base / S['channels']['Creator marketplaces']['vpd']:.1f}", "adv_agency": f"{base / S['channels']['Agencies']['vpd']:.1f}",
       "median_discount": pct(D["median_discount"]), "cpm_1x": f"${pts[1.0]:.2f}", "cpm_6x": f"${pts[6.0]:.2f}"}
out = re.sub(r"\{\{table:(\w+)\}\}", lambda m: T[m.group(1)], tpl)
out = re.sub(r"\{\{(\w+)\}\}", lambda m: str(ctx[m.group(1)]) if m.group(1) in ctx else m.group(0), out)
(ROOT / "README.md").write_text(out)
print("built:", ", ".join(f"{c} {S['channels'][c]['vpd']:.0f}" for c in ORDER))
