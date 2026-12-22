# Slowlock Screen Time Report 2027

How far off is your screen time guess? An open study by [Slowlock](https://benderlabs.app/slowlock/en/), the iPhone app that shows on a day clock when you reach for your phone.

Each participant answers two questions in this order:

1. How long were you on your phone yesterday? A guess, locked in before checking.
2. What does iPhone Screen Time say for yesterday? The measured value from Settings.

The result is one number per person: measured minus estimated, in minutes.

**Take part (30 seconds, no account):** [benderlabs.app/slowlock/en/study/](https://benderlabs.app/slowlock/en/study/) · Deutsch: [benderlabs.app/slowlock/studie/](https://benderlabs.app/slowlock/studie/)

## Why this study exists

Ask people about their phone time and you get a smaller number than when you measure it. For Germany, two current sources are 1 hour 25 minutes a day apart:

| Source | Method | Sample | Time per day |
|---|---|---|---:|
| [Bitkom Research](https://www.bitkom.org/Presse/Presseinformation/Nutzung-Smartphone-180-Minuten-pro-Tag), March 5, 2026 | Phone survey, self-estimate, January 2026 | 1,006 people aged 16 and over, 861 of them smartphone users | 3 h 00 min |
| [KiQuNu study, part 1](https://detoxi.info/kiqunu-studie/) (detoxi Health and OFFIS), 2026 | Measured by a study app over 14 days, Android only, screen-on time, May and June 2026 | Whole study: 1,285 people aged 18 to 65, self-selected; number measured not stated | 4 h 25 min (median) |
| Difference | Measurement versus survey | two different samples | 1 h 25 min (+47.2%) |

That difference shows the order of magnitude, not an exact estimation error: the two studies asked different people, and KiQuNu measured Android devices only. Internationally, a preregistered meta-analysis of 106 effect sizes found the same pattern: self-reported media use correlates only moderately with logged use and is rarely accurate ([Parry et al., Nature Human Behaviour 2021](https://doi.org/10.1038/s41562-021-01117-5)).

This study takes both numbers from the same person. The result is an estimation error per person instead of a difference between two studies.

## What is in this repository

| File | Content |
|---|---|
| [METHOD.md](METHOD.md) | The method, fixed before the analysis, and its limits |
| [DATA.md](DATA.md) | Every field of the public JSON and CSV, with units and publication thresholds |
| [fetch.py](fetch.py) | Reads the current aggregate figures, Python standard library only |
| [snapshots/](snapshots/) | The public figures as they stood on a given day |
| [CITATION.cff](CITATION.cff) | How to cite the study |

## Current figures

The figures change with every entry, so this file does not repeat them. Read them live:

```bash
curl https://benderlabs.app/api/studie.php
```

```bash
python3 fetch.py
```

Only aggregated values are published: medians from 5 entries, the breakdown by age group and by biggest time sink from 500 entries and with at least 30 entries per group. Below those thresholds the fields are `null` or absent, never estimated.

The study has been open since November 22, 2026. Slowlock itself is on the App Store from December 15, 2026.

## Use and citation

Figures and charts from the study page are free for editorial use with attribution:

> Source: Slowlock, Screen Time Report 2027, benderlabs.app/slowlock/en/study/

Always quote the number of entries and the date together with a figure. The sample selects itself and is not representative of the population; see [METHOD.md](METHOD.md).

Questions: hello@benderlabs.app

---

## Kurzfassung auf Deutsch

Offene Erhebung von [Slowlock](https://benderlabs.app/slowlock/): Erst die eigene Bildschirmzeit von gestern schätzen, dann den echten Wert aus den iPhone-Einstellungen ablesen. Gemessen wird der Schätzfehler je Person in Minuten. Veröffentlicht werden nur zusammengefasste Werte: Mediane ab 5 Einträgen, Altersgruppen ab 500 Einträgen und mit mindestens 30 Einträgen je Gruppe. Mitmachen dauert 30 Sekunden und braucht kein Konto: [benderlabs.app/slowlock/studie/](https://benderlabs.app/slowlock/studie/)
