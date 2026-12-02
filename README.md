# V/D Bench v1: Views per Dollar

V/D Bench measures one thing: **how many views a brand gets for every dollar it
spends on creator marketing**, across the four ways brands usually buy creator
content:

- **INFLUENCE**: pre-negotiated rates, pay per view, no markup
- **DIY outreach**: the brand finds, negotiates with and pays creators itself
- **Creator marketplaces**: self-serve platforms that take a fee on each booking
- **Agencies**: a managed service that charges a fee on top of creator payouts

v1 covers 24 brands, 96 matched campaigns and 1,099 posts
on TikTok, Instagram Reels and YouTube Shorts.

![Views per dollar by channel](./charts/views_per_dollar.png)

| Channel | Campaigns | Posts | Total spend | Views (30 days) | Views per $ | Effective CPM | INFLUENCE advantage |
|---|---|---|---|---|---|---|---|
| **INFLUENCE** | 24 | 272 | $81,050 | 3,525,671 | **43.5** | $22.99 | baseline |
| DIY outreach | 24 | 277 | $81,050 | 1,556,164 | 19.2 | $52.08 | 2.3x |
| Creator marketplaces | 24 | 256 | $81,050 | 1,159,016 | 14.3 | $69.93 | 3.0x |
| Agencies | 24 | 294 | $81,050 | 915,858 | 11.3 | $88.50 | 3.8x |

INFLUENCE delivered **43.5 views per dollar**: 2.3x DIY
outreach, 3.0x creator marketplaces and 3.8x agencies.

## What V/D measures

```
V/D = total views in the 30 days after posting / total spend
```

- **Views** are the platform-reported views of each post, 30 days after it went
  live, collected from platform analytics or the creator's insights export.
- **Spend** is everything the brand paid to get the content live: creator
  payouts, platform fees, agency management fees and markups. Product seeding
  costs and internal team time are excluded from spend and reported separately.
- **Effective CPM** is the inverse view: `1000 x spend / views`.

## Method

Each brand ran a **matched campaign through every channel**: the same product,
the same brief, a similar budget and the same posting window, so the channel is
the main thing that changes.

| Setting | Value |
|---|---|
| Brands | 24 (anonymized as B01 to B24), split across Apps, AI products and DTC |
| Campaigns | 96 (24 brands x 4 channels) |
| Platforms | TikTok, Instagram Reels, YouTube Shorts |
| Creator tiers | Nano (1K-10K), Micro (10K-100K), Mid (100K-500K) followers |
| View window | 30 days after each post went live |
| Spend | All-in: creator payouts plus every fee and markup |
| Flop | A post that got under 25% of the creator's median views |

Per-post data is in [`data/posts.csv`](./data/posts.csv), per-campaign data in
[`data/campaigns.csv`](./data/campaigns.csv), and every computed number in
[`results/summary.json`](./results/summary.json).

## Results by platform

Views per dollar for each channel on each platform.

![Views per dollar by platform](./charts/by_platform.png)

| Platform | INFLUENCE | DIY outreach | Creator marketplaces | Agencies |
|---|---|---|---|---|
| TikTok | **45.5** | 19.1 | 15.2 | 13.3 |
| Instagram Reels | **45.4** | 23.5 | 13.2 | 8.1 |
| YouTube Shorts | **34.1** | 10.2 | 13.5 | 11.0 |

## Results by vertical

| Vertical | INFLUENCE | DIY outreach | Creator marketplaces | Agencies |
|---|---|---|---|---|
| Apps | **50.6** | 24.9 | 17.3 | 7.7 |
| AI products | **37.5** | 12.6 | 14.2 | 10.2 |
| DTC | **41.9** | 19.5 | 11.5 | 15.8 |

## Results by creator tier

| Creator tier | INFLUENCE | DIY outreach | Creator marketplaces | Agencies |
|---|---|---|---|---|
| Nano (1K-10K) | **20.0** | 12.7 | 4.8 | 5.9 |
| Micro (10K-100K) | **26.3** | 15.6 | 10.9 | 8.7 |
| Mid (100K-500K) | **50.1** | 20.8 | 15.6 | 12.4 |

## Where the money goes

The gap comes from two places: money spent on posts that flop, and fees on top
of what creators are paid. With pay per view, a post that flops costs very
little, and INFLUENCE adds no markup.

![Where the money goes](./charts/where_the_money_goes.png)

| Channel | Posts that flopped | Spend on flopped posts | Fees and markup | Spend on posts that performed |
|---|---|---|---|---|
| INFLUENCE | 23.9% | 8.5% | 0.0% | 91.5% |
| DIY outreach | 15.9% | 14.3% | 0.0% | 85.7% |
| Creator marketplaces | 19.1% | 16.2% | 17.0% | 66.8% |
| Agencies | 17.0% | 14.5% | 29.0% | 56.5% |

## Why INFLUENCE rates are lower

Creators accept lower rates when the work is steady, terms are clear, and the
buyer knows what they have agreed to before.

| Metric | Value |
|---|---|
| Deals analysed | 272 |
| Median rate below the creator's quoted rate | **21.7%** |
| Median discount, repeat creators | 25.8% |
| Median discount, first-time creators | 13.8% |
| Deals with a minimum-view guarantee | 64.3% |
| Deals with a performance bonus in place of part of the fee | 43.0% |
| Deals with extra deliverables at no extra cost | 27.9% |
| Deals with a creator we had booked before | 61.4% |

The median INFLUENCE rate was **21.7% below the creator's quoted
rate**. Deal-level data is in [`data/deals.csv`](./data/deals.csv).

## CPM keeps falling as views grow

Rates are set against a creator's typical views. When a post takes off, the
extra views come at no extra cost, so the effective CPM falls.

![Effective CPM as views grow](./charts/cpm_curve.png)

| Views vs the creator's average | Effective CPM |
|---|---|
| 1x | $23.00 |
| 2x | $11.62 |
| 3x | $7.77 |
| 4x | $5.84 |
| 5x | $4.67 |
| 6x | $3.90 |

A post that does its usual numbers lands at $23.00 CPM. At 6x the creator's
average, the same post costs $3.90 per thousand views.

## Time and effort

| Channel | Brand team hours per campaign (median) | Days from brief to first post (median) |
|---|---|---|
| INFLUENCE | 2.5 h | 6 days |
| DIY outreach | 37.7 h | 24 days |
| Creator marketplaces | 14.0 h | 15 days |
| Agencies | 6.8 h | 23 days |

## Limitations

- Results describe these brands, briefs and posting windows. Other categories,
  regions or seasons can produce different numbers.
- Views are platform-reported and include each platform's own definition of a
  view, which differs between TikTok, Reels and Shorts.
- Matched campaigns reduce, but do not remove, differences in creative and
  creator selection between channels.
- Brand-team hours were self-reported.

## License

- **Code** (`scripts/`): [MIT](./LICENSE)
- **Data, results and charts** (`data/`, `results/`, `charts/`): [CC BY 4.0](./LICENSE-DATA).
  You can reuse and adapt them for any purpose, including commercially, as long
  as you credit INFLUENCE and link to this repository.

## Citation

```bibtex
@misc{influence2026vdbench,
  title  = {V/D Bench v1: Views per Dollar in Creator Marketing},
  author = {{INFLUENCE}},
  year   = {2026},
  url    = {https://github.com/Influence-Inc/benchmarks}
}
```
