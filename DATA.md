# Data

All times are whole minutes per day. Dates are UTC calendar days in the form `YYYY-MM-DD`.

## JSON: current figures

```
GET https://benderlabs.app/api/studie.php
```

| Field | Type | Meaning | Published |
|---|---|---|---|
| `ok` | boolean | Request succeeded | always |
| `n` | integer | Number of valid entries | always |
| `median_geschaetzt` | integer or null | Median of the guesses (question 1), minutes | from 5 entries |
| `median_echt` | integer or null | Median of the measured values (question 2), minutes | from 5 entries |
| `median_diff` | integer or null | Median of the estimation error per person, measured minus estimated, minutes | from 5 entries |
| `stand` | string or null | Day of the most recent entry | once an entry exists |
| `ab_werte` | integer | Threshold for the medians, currently 5 | always |
| `ab_report` | integer | Threshold for the breakdowns, currently 500 | always |
| `gruppen` | array | Breakdown by age group | from 500 entries |
| `apps` | array | Breakdown by biggest time sink | from 500 entries |

`median_diff` is the median of the individual differences. It is not the difference of the two medians, and the two can deviate from each other.

Each element of `gruppen` and `apps`:

| Field | Type | Meaning |
|---|---|---|
| `gruppe` | string | Group key, see below. An empty string stands for “prefer not to say”. |
| `n` | integer | Entries in this group, at least 30 |
| `median_geschaetzt`, `median_echt`, `median_diff` | integer | As above, within the group |

Groups with fewer than 30 entries are left out entirely.

### Group keys

| Breakdown | Keys |
|---|---|
| Age group | `u20`, `20-29`, `30-39`, `40-49`, `50-59`, `60+` |
| Biggest time sink | `instagram`, `tiktok`, `youtube`, `whatsapp`, `safari` (browser and news), `reddit`, `andere` (another app) |

## CSV: breakdown

```
GET https://benderlabs.app/api/studie.php?format=csv
```

Available from 500 entries. Before that the request returns status 404 with a short JSON message and the current `n`.

The first line is a comment starting with `#` that names the source and the day of the most recent entry. Then:

| Column | Meaning |
|---|---|
| `merkmal` | `gesamt` (all entries), `alter` (age group) or `app` (biggest time sink) |
| `gruppe` | `alle`, a group key from the table above, or `ohne_angabe` for “prefer not to say” |
| `n` | Entries in the row |
| `median_geschaetzt_min` | Median guess, minutes |
| `median_gemessen_min` | Median measured value, minutes |
| `median_schaetzfehler_min` | Median estimation error, minutes |

## What is never published

Individual entries. The public interface returns aggregates only, and no row describes fewer than 30 people except the overall medians, which start at 5 entries.

## Snapshots

`snapshots/YYYY-MM-DD.json` holds the JSON response as it stood on that day, unchanged. The history of this folder is the public record of how the figures developed.
