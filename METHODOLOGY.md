# How we sampled common products across Gulf storefronts

**Ghaith Abdullah · Dynamic ORD · 24 December 2026**

## Research question

When a retailer publishes a product page, how much useful product information appears in the structured data delivered with that page? We studied the original HTTP response. Properties may also exist in dynamically rendered content, merchant feeds, other markup or separate services.

## Selection and changes from the pilot

We expanded the target from 30 to 60 storefronts and used catalogue overlap for product selection. We did not obtain comparable city-level Google positions. Search order did not determine the product draw or the main catalogue rates. We used web searches about household goods, home accessories, furniture and consumer electronics in Abu Dhabi, Doha and Riyadh, supplemented with known local retailers. The panel is purposive. We screened for local catalogue paths and sufficient product-like URLs, then fixed 20 storefronts per market. Each domain appears once. The storefronts may have related owners or use the same commerce platform. Kuwait was unnecessary.

Markets describe the storefront or locale, not the shopper's location. The research computer did not simulate a local shopper. We retained mixed-language results. A market path, currency or sitemap listing on its own cannot establish current inventory, local delivery or checkout eligibility. Do not extrapolate to national markets.

## Search visibility

The [original discovery list](data/discovery-hosts.csv) preserves hostnames grouped by market and category. The category codes kitchenware, furniture, home and consumer correspond to the four query families in the [follow-up results](data/search-results.csv). The original list supports a membership check only. Its rows are sorted within each group and contain no original positions.

On 24 December 2026 we ran each of the 12 English queries once through a general web search service. The CSV gives the exact wording and the first ten source URLs in returned order for each query. We included all page types and kept repeated hosts. We removed tracking parameters (msockid, trk and hc_location) and fragments for publication. The city was part of the query. We did not set a device or simulate a local search location. These are observations of source order, with no verified Google organic positions. A new search can yield different results.

For each URL we lowercased the hostname, removed a leading www. and matched it to the same market in [storefronts](data/storefronts.csv). We kept other subdomains distinct. A match identifies the host even if the URL points to a different locale or a non-product page. The panel_market_match column is 1 for a match and 0 otherwise. There were 44 matches in 120 results across 11 queries. The Doha electronics search alone returned four pages from one shop at positions 1, 2, 3 and 5.

| Market | Stores in first 10 | Stores with assessable records | Stores affected | Affected / assessed records |
|---|---:|---:|---:|---:|
| AE | 8 | 7 | 2 | 51 / 497 |
| QA | 13 | 11 | 7 | 129 / 878 |
| SA | 4 | 4 | 2 | 20 / 340 |
| All | 25 | 22 | 11 | 200 / 1,715 |

Each store counts once at its best position across queries. Seven appeared first, ten within three positions, 15 within five and 25 within ten. All 25 also appeared in the original discovery list. Because those searches helped select the panel, this overlap cannot measure general market visibility. The independent catalogue draw supplies the product counts. We cannot infer product rankings or an effect of description quality on visibility.

Run [verify_search.py](scripts/verify_search.py) offline to check both lists, the cumulative counts and the catalogue comparison.

## From catalogues to a draw

1. We consulted each host's robots file, respected exclusions and fetched public sitemap indexes and child files. We used a bounded crawl. Generally we opened at most seven sitemap documents per host, prioritizing product links and omitting irrelevant routes. Available files varied by host. See [the exact URL sets](data/sources.csv). The sample can inherit order effects from these files.
2. We retained distinct same-host HTTPS URLs, filtered locale and non-product paths, and inspected recurring words in product slugs. We built a vocabulary from the catalogues. The first matching phrase in the longest path segment supplied one label, with longer phrases taking priority at the same position. See [selection code](scripts/pick.py). Terms such as table, pot and Galaxy can describe accessories or several types of objects. The four families are retrieval aids. We did not infer category-specific failure rates from them.
3. We counted each label once per host for overlap. A label needed at least four storefronts across all three countries, with at least one in each country. This rule measures shared product vocabulary. A particular SKU need not be sold by every shop. Focusing on shared vocabulary favors descriptive, English-language URLs and can exclude coded or Arabic-only URLs.
4. We sorted eligible URLs in each storefront by the hexadecimal SHA-256 digest of the UTF-8 string `gulf-common-v2|` followed immediately by the original URL. We took the first 100 without replacement, or all available if fewer. One store supplied 42. This produced 5,942 URL candidates. The unit at selection is a URL. It can include variants, category false positives, discontinued products and repeated pages.
5. We kept failed draws, redirected requests and exclusions in the denominator trail. We did not replace observations based on their error counts. Requests ran across hosts concurrently, with a delay per host. After four consecutive unsuccessful responses or an access or rate denial, the first pass suspended the remaining queue for that host. We revisited selected temporary failures and same-host redirects, respecting restrictions. A 403 stopped further collection at that host. The final status and response time are in the row file. Suspended entries can have a decision timestamp without a request.

## Parsing and denominators

We inspected successfully parsed HTTP 200 responses for Product objects in JSON-LD and HTML microdata. We counted Product records within graphs and arrays. An HTTP 200 response may be a generic page. A zero count means the extractor found no recognized Product record in the initial HTML. The parser does not resolve all external references, RDFa, microdata itemref links or JavaScript. A product group may have many variants. We excluded both zero and multiple matches from field checks. Among single matches we retained the first observation per host and declared canonical URL, falling back to final URL. Canonicals are publisher hints. They can combine variants or leave duplicates.

All percentages are unweighted counts of flagged observations divided by the assessable observations for that test, rounded for display. Each row can trigger multiple signals. The observation file uses blank cells for inapplicable metrics. A zero denotes a test with no flag. The report gives storefront counts as well as page counts. No confidence interval or causal conclusion is justified for a convenience panel with shared templates.

| Screen | Exact scope |
|---|---|
| Blank description | No nonempty normalized text value in the extracted Product description. |
| Name repeated | One distinct nonempty description and a name. Compare after case folding, HTML cleanup, Unicode NFC and whitespace normalization. |
| Blank or repeated | Union of those two conditions. Exclude products with multiple distinct descriptions. |
| Reuse | The same normalized nonempty description occurs on two or more retained records in the same storefront. Count every member of each group. Variants may reasonably share text. |
| Length | Unicode character counts after normalization. Name over 150, description over 5,000, description below 30. Only assess present text, and exclude conflicting description values. |
| Possible cutoff | Description ends with three dots or an ellipsis. For a stronger test, look for the exact normalized prefix of at least 45 characters with further non-ellipsis text elsewhere in the same HTML after removing scripts, styles, templates, SVG and noscript. Adjacent elements and hidden text can create false matches. |
| Specification fields | None of additionalProperty, width, height, depth, weight, size, material, color or model has a populated top-level value. Applicability varies. |
| Dimensions | Among names containing three numeric measurements separated by x or × and ending in mm or cm, flag absence of all three direct keys width, height and depth. Measurements may describe packaging or appear in other properties. |
| Identifier | No readable SKU, MPN or GTIN variant in the product object. These identifiers are not interchangeable. |
| Currency | A parsed direct offer currency exists, but none matches AED, QAR or SAR for the storefront. Alternate settlement currencies can be intentional. |
| Multiple descriptions | More than one distinct description in one product object. Distinct sections are not necessarily duplicate content. |

## Quality review

The researcher workflow used automated screening plus targeted inspection of selected source fields and longer page passages. It did not manually validate every row. The pilot pages were not appended to the sample. The review checks and examples are in [the field notes](FIELD-NOTES.md). No seller dashboard, rejection notice, traffic, revenue, citation frequency or deployment outcome was measured.

## Reference points

- [Google product data specification](https://support.google.com/merchants/answer/7052112?hl=en) and [text length guidance](https://support.google.com/merchants/answer/14989281?hl=en)
- [Google merchant listing markup](https://developers.google.com/search/docs/appearance/structured-data/merchant-listing)
- [Meta catalogue guidance](https://www.facebook.com/business/tools/shops/catalog-data)
- [Schema.org Product](https://schema.org/Product)
- [Dynamic ORD and the G.A.I.T.H Framework™](https://dynamicord.com/ranks)

These are interpretation guides. The measured fields belong to public product pages. Merchant systems may receive different values and may change their requirements.
