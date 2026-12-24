# Gulf retail product data study

**Ghaith Abdullah · Dynamic ORD · December 2026**

![Gulf retail product data study](figures/cover.png)

**669 of 4,290 assessable product records had a blank description or copied the name exactly.** The pattern appeared in 28 of the 51 storefronts that contributed to this test. Three Saudi storefronts accounted for 300 of the 669 observations.

[Read the article](ARTICLE.md) · [Methodology](METHODOLOGY.md) · [Field notes](FIELD-NOTES.md) · [Country results](data/rates.csv)

## Which stores surfaced in search?

Seven storefronts appeared first at least once across 12 web searches. Ten appeared in the first three results, 15 in the first five and 25 in the first ten. These counts overlap. Of the 22 matched stores with assessable descriptions, 11 had at least one blank or title-only description. That affected **200 of 1,715 records (11.7%)** in their independently sampled catalogues.

[Original discovery hosts](data/discovery-hosts.csv) · [120 follow-up results](data/search-results.csv) · [Search method and limits](METHODOLOGY.md#search-visibility) · [Verification script](scripts/verify_search.py)

## What we measured

We sampled 5,942 candidate URLs across 60 storefronts in three Gulf markets. We looked for common product vocabulary across catalogues before choosing pages. This is a study of initial HTML responses in a selected panel. The data do not establish Google rankings, national prevalence or merchant feed rejection rates.

| Storefront market | Drawn | Parsed | Distinct single records | Blank or title-only | Rate |
|---|---:|---:|---:|---:|---:|
| UAE | 2,000 | 1,855 | 1,449 | 158 / 1,352 | 11.7% |
| Qatar | 2,000 | 1,896 | 1,342 | 150 / 1,342 | 11.2% |
| Saudi Arabia | 1,942 | 1,942 | 1,596 | 361 / 1,596 | 22.6% |
| All | 5,942 | 5,693 | 4,387 | 669 / 4,290 | 15.6% |

We set aside 97 records with several distinct descriptions in the main test. Among 249 unassessed URLs, 151 returned 404, three returned 503 and one returned 403. Collection stopped at that host, leaving 94 entries unrequested.

![Product data checks with counts and percentages by market](figures/signals.png)

## Reproduce the results

Run these commands in the repository root with Python 3.11 or later. The first three checks use the standard library. They operate offline.

```sh
python scripts/verify_draw.py
python scripts/report.py
python scripts/verify_search.py
python -m pip install -r requirements.txt
python scripts/figures.py
```

The [sampling frame](data/frame.csv.gz) contains 193,679 rows of URL hashes, draw keys, market codes, hosts and labels. The draw verifier checks the eligibility rule, the selected keys and the order of the 5,942 public URLs. The [observations](data/observations.csv) contain source hashes, extraction status, lengths and flags. Response snapshots and full product copy are omitted. Sites change, so a later retrieval may differ.

- [Source inventory](data/sources.csv) records XML URL sets before URL filtering. Some files include links to nested maps.
- [Catalogue overlap](data/overlap.csv) gives the storefront counts for each term. The four broad labels serve discovery only.
- [Coverage](data/coverage.csv) separates pages with zero, one or multiple detected records and repeated canonical URLs.
- [Storefront counts](data/storefronts.csv) show the contribution of each domain to the main finding.
- [Rates](data/rates.csv) includes the affected and assessed product and storefront counts for each signal.
- [Selection](scripts/pick.py), [extraction](scripts/extract.py), [continuation checks](scripts/compare.py) and [row assembly](scripts/prepare.py) document the collection workflow. These stages require the original local catalogue files, HTML snapshots and network logs. They are separate from the offline reproduction commands.

The [methods](METHODOLOGY.md) define every denominator. Several checks may flag the same record. Adding percentages across checks would double count those records.
