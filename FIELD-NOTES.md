# Field notes

These are selected source checks, chosen to explain how to read the tables. They do not contribute any extra observations. Match the host and draw number in [observations.csv](data/observations.csv) to see the URL, snapshot hash and screening results.

| Storefront and draw | What the page supplied | How we interpreted it |
|---|---|---|
| www.danubehome.com · 1 | A coffee table had the same 37-character name and description. | The description added no information to that record. The storefront may have more content elsewhere. |
| tamkeenstores.com.sa · 1 | The 62-character title of a red electrical grill also appeared as the description. | Repeating a model number can be useful. The test requires the entire field to match. |
| www.carrefourksa.com · 1 | A recliner had a SKU and an empty description value. | A field can exist in JSON and still contain no text. |
| www.extra.com · 1 | The earbuds had an identifier and an empty description. | The empty-field signal does not establish a merchant feed failure. |
| www.aceqatar.com · 1 | The name carried 76 x 49 x 71.5 cm. The Product properties omitted direct width, height and depth. | The dimensions are present as text. Verify the order before mapping. |
| alhome.com · 1 | The description stopped at “harmonious…” and the longer HTML passage continued “harmoniously blends”. | A real mid-word difference. Its cause is unknown. |
| uae.sharafdg.com · 12 | A juicer had a 200-character name and several description elements. | Length risk if copied verbatim. Several descriptions were excluded from the binary description test. |
| www.alrugaibfurniture.com · 1 | An en-ae console table offered SAR. Its country selector also indicated SAR for the UAE. | The storefront setting corroborated the offer. We did not label this a pricing error. |
| store974.com · 1 | Two Product objects for a gaming mouse, one including a SKU. | We excluded this page from single-record counts. Two objects do not prove two products. |
| alahrar.ae · 6 | A bottle description contained “Overview Specification Description”. | This looks like tab labels. It counts as text, so a blank-field check alone would miss it. |

A repeated template can affect many pages. Reviewers should check common fields across stores, then examine individual cases where a direct comparison is possible. Pages can change after the capture date.
