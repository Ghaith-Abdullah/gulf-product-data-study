# What 60 Gulf storefronts tell us about missing product descriptions

**Ghaith Abdullah · Dynamic ORD**

The coffee table had a name. Its description was exactly the same 37 characters.

“Cerinza Coffee Table - Black / Golden” told me what to call it. Would it fit between my sofa and the TV? What was the top made of? The description in the product markup offered no extra help.

We wanted to know how often that happens. At Dynamic ORD, we sampled 5,942 product-like URLs from 60 online storefronts across the UAE, Qatar and Saudi Arabia. We looked at the information a shopping service could read in the HTML a store sends first.

**669 of 4,290 assessable records, or 15.6%, had a blank description or repeated the name word for word.** That included 450 blanks and 219 exact matches. We found at least one of those patterns on 28 of the 51 storefronts that contributed to this test.

## One template can change a country's result

![Blank or title-only descriptions affected 11.7% of tested UAE records, 11.2% in Qatar and 22.6% in Saudi Arabia.](figures/descriptions.png)

Saudi Arabia had the highest share in our sample. Look at the stores behind that bar. Just three storefronts accounted for 300 of the 361 Saudi flags. All 100 tested records from each had the same problem, either a blank description or a copy of the name.

Leave those three out as a sensitivity check and the Saudi rate moves from 22.6% to 4.7%. We kept them in the published results. The change shows how much one catalogue template can influence a comparison.

For a retailer, that concentration is useful. Before paying someone to rewrite hundreds of descriptions, trace one item from your catalogue system to the live page. A single field mapping may explain the pattern.

## How we chose the products

We started with the stores. We selected 20 storefronts per market across furniture, home goods, household supplies and consumer electronics. The panel includes shops we found through capital-city searches and known regional retailers. We had no comparable Google position data, so this is a catalogue study.

We looked for recurring words in sitemap URLs. “Table” appeared as a label on 50 storefronts and “tray” on 45. We kept 159 labels found in all three markets and on at least four storefronts overall. These labels can be broad. A flowerpot and a cooking pot can share a word.

We used a reproducible random draw of up to 100 URLs per store. One store yielded 42 eligible URLs. A failed page stayed in the log. We never replaced a clean page with a worse example.

![Of 5,942 sampled URLs, 5,693 responses were parsed and 4,387 records retained for field checks.](figures/coverage.png)

We parsed 5,693 responses. On 697, we found no recognized Product record in the initial HTML. Another 586 contained several records, sometimes for variants. After removing 23 repeated page identities, we had 4,387 records for field checks. We set aside 97 records with several distinct descriptions for the main comparison.

## What else turned up

![Product data checks by storefront market, including missing identifiers, repeated descriptions, length and dimensions.](figures/signals.png)

**The size was in the name.** We found 134 product names containing three measurements in centimetres or millimetres. In 112 of those records, the product had no direct width, height or depth keys. One folding table listed 76 × 49 × 71.5 cm. A person could see the numbers. A filter looking for a width field would need another source. Never guess which number represents height or whether the figures describe the carton.

**Some descriptions stopped halfway through a word.** On a bed page the structured text ended at “harmonious…” while the page continued “harmoniously blends…”. We found 140 descriptions ending in an ellipsis. For 61 of those, we matched the same opening text to a longer passage in the HTML. Those matches came from 2 storefronts. A preview field is worth checking here.

**Different products sometimes shared the same copy.** We counted 196 of 3,840 descriptions that matched another sampled record in the same shop. Some variants can share useful copy. A description consisting of “Overview Specification Description” deserves a closer look. It reads like navigation labels.

**A currency difference can be intentional.** One UAE storefront returned Saudi riyals in its offer data. Its country selector also showed the UAE with Saudi riyals. We kept that as a review signal. There was no basis to call it a checkout error.

## What Google and Meta would actually receive

We counted 63 product names above 150 characters and 0 descriptions above 5,000. Those are [Google Merchant Center field limits](https://support.google.com/merchants/answer/7052112?hl=en) if a retailer submits those values unchanged. A storefront can send a shorter title through a separate feed.

We also found 109 descriptions shorter than 30 characters, below [Meta’s recommended range](https://www.facebook.com/business/tools/shops/catalog-data). We had no access to merchant accounts. We cannot infer a rejection, lost sale or missing AI citation from a page field.

## How I would fix the source

At Dynamic ORD we use [RANKS](https://dynamicord.com/ranks) to apply the G.A.I.T.H Framework™. Here is the repair sequence I would use for that coffee table.

**Relevance.** Start with the buyer’s question. Will it fit? Collect the assembled dimensions and the unit. This is Intent Mapping.

**Authority.** Check the supplier sheet against the selected variant. Generative Intelligence can help compare records. A person should resolve conflicting values. Human Psychology matters here because a buyer needs a reason to trust the answer.

**Navigation.** Follow the selected variant to its canonical page. Apply Technical Precision by feeding the same verified values to the page, structured data and channel exports.

**Keywords.** Keep the model and distinguishing details in the name. Use the description to explain materials, fit and care in the shopper’s language. Leave out facts the supplier has yet to confirm.

**Success.** Use Analytics Integration to rerun the same checks on the same IDs. Compare the outgoing feeds with the merchant diagnostics. Track clicks, citations and orders separately.

That is the proposed repair plan. We did not change any of the stores in this study.

## Reproduce the study

The [research files and methodology](README.md) include the selection rules, URL hashes, observation rows and chart calculations. The results apply to this sample. They cannot tell us how often the problem occurs across every retailer in a country.

## Frequently asked questions

### Why did you sample common product types?

A laptop and a lamp need different specifications. We looked for product terms that occurred in all three markets, then drew URLs within each storefront. We did not require the same brand or model everywhere.

### Did you check 6,000 products?

We drew 5,942 candidate URLs. We retained 4,387 distinct single-product records for field checks. The main description test covered 4,290. The coverage table explains each exclusion.

### Does an empty structured description mean the product page is empty?

No. A shopper can read a perfectly good description on the page while a service reading its structured data gets an empty field. Check both views and the actual outbound feed.

### Will fixing these fields improve search rankings or AI citations?

A clear product record gives systems more consistent facts to work with. We measured the data available to them. Rankings, citations and conversions require separate tracking before and after a change.

### Which field should a retailer fix first?

Start with a high-volume template where the description is empty or copies the title. Correct the source mapping, check a few variants and rerun the same tests across the affected catalogue.
