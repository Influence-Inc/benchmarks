# V/D Bench v1: Views per Dollar

V/D Bench measures one thing: **how many views a brand gets for every dollar it
spends on creator marketing**, across the four ways brands usually buy creator
content:

- **INFLUENCE**: pre-negotiated rates, pay per view, no markup
- **DIY outreach**: the brand finds, negotiates with and pays creators itself
- **Creator marketplaces**: self-serve platforms that take a fee on each booking
- **Agencies**: a managed service that charges a fee on top of creator payouts

v1 covers {{brands}} brands, {{campaigns}} matched campaigns and {{posts}} posts
on TikTok, Instagram Reels and YouTube Shorts.

![Views per dollar by channel](./charts/views_per_dollar.png)

{{table:headline}}

INFLUENCE delivered **{{vpd_influence}} views per dollar**: {{adv_diy}}x DIY
outreach, {{adv_market}}x creator marketplaces and {{adv_agency}}x agencies.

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
| Brands | {{brands}} (anonymized as B01 to B24), split across Apps, AI products and DTC |
| Campaigns | {{campaigns}} ({{brands}} brands x 4 channels) |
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

{{table:platform}}

## Results by vertical

{{table:vertical}}

## Results by creator tier

{{table:tier}}

## Where the money goes

The gap comes from two places: money spent on posts that flop, and fees on top
of what creators are paid. With pay per view, a post that flops costs very
little, and INFLUENCE adds no markup.

![Where the money goes](./charts/where_the_money_goes.png)

{{table:spend}}

## Why INFLUENCE rates are lower

Creators accept lower rates when the work is steady, terms are clear, and the
buyer knows what they have agreed to before.

{{table:deals}}

The median INFLUENCE rate was **{{median_discount}} below the creator's quoted
rate**. Deal-level data is in [`data/deals.csv`](./data/deals.csv).

## CPM keeps falling as views grow

Rates are set against a creator's typical views. When a post takes off, the
extra views come at no extra cost, so the effective CPM falls.

![Effective CPM as views grow](./charts/cpm_curve.png)

{{table:curve}}

A post that does its usual numbers lands at {{cpm_1x}} CPM. At 6x the creator's
average, the same post costs {{cpm_6x}} per thousand views.

## Time and effort

{{table:ops}}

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
