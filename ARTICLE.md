# What search visibility hides about product data at 60 Gulf stores

The coffee table had a name. Its description was exactly the same 37 characters.

“Cerinza Coffee Table - Black / Golden” told me what to call it. Would it fit between my sofa and the TV? What was the top made of? The description in the product markup offered no extra help.

We wanted to know how often that happens. At Dynamic ORD, we sampled 5,942 product-like URLs from 60 online storefronts across the UAE, Qatar and Saudi Arabia. We looked at the information a shopping service could read in the HTML a store sends first.

**669 of 4,290 assessable records, or 15.6%, had a blank description or repeated the name word for word.** That included 450 blanks and 219 exact matches. We found at least one of those patterns on 28 of the 51 storefronts that contributed to this test.

## Which stores showed up first in search?

When we looked for kitchenware in Doha, the first result took us to a retailer’s homepage. In our separate sample of 99 assessable product records from that store, 57 had a blank description or repeated the product name. Finding the shop was easy. Learning what distinguished one product from another was a different question.

We went back to the 12 searches we used to find stores in Abu Dhabi, Doha and Riyadh. Our original results included 25 of the 60 storefronts. When we repeated the searches, the same 25 appeared among the first ten sources returned for at least one query. Thirteen were in Qatar, eight in the UAE and four in Saudi Arabia.

Seven storefronts appeared first at least once. Ten appeared in the first three results and 15 in the first five. Those counts overlap. A single shop could also take several places. In the Doha electronics search, four pages from one store occupied positions 1, 2, 3 and 5.

We could assess descriptions for 22 of those 25 storefronts. Eleven had at least one blank or title-only description. Across their catalogues, 200 of the 1,715 records we checked had that problem (11.7%).

These positions describe the order in which our web search returned sources. We didn’t measure Google rankings. We matched stores by website and market, then checked products drawn independently from their sitemaps. We can’t say that the 200 affected products appeared in search or that their descriptions influenced where the stores appeared.

## One template can change a country's result

![Blank or title-only descriptions affected 11.7% of tested UAE records, 11.2% in Qatar and 22.6% in Saudi Arabia.](figures/descriptions.png)

Saudi Arabia had the highest share in our sample. Look at the stores behind that bar. Just three storefronts accounted for 300 of the 361 Saudi flags. All 100 tested records from each had the same problem, either a blank description or a copy of the name.

Leave those three out as a sensitivity check and the Saudi rate moves from 22.6% to 4.7%. We kept them in the published results. The change shows how much one catalogue template can influence a comparison.

For a retailer, that concentration is useful. Before paying someone to rewrite hundreds of descriptions, trace one item from your catalogue system to the live page. A single field mapping may explain the pattern.

## How we sampled products across the UAE, Qatar and Saudi Arabia

We selected 20 storefronts per market across furniture, home goods, household supplies and consumer electronics. We combined stores found through searches for each capital with known regional retailers. That gave us equal numbers of storefronts in each market. Search position played no part in selecting products within a store.

We looked for recurring words in sitemap URLs. “Table” appeared as a label on 50 storefronts and “tray” on 45. We kept 159 labels found in all three markets and on at least four storefronts overall. These labels can be broad. A flowerpot and a cooking pot can share a word.

We used a reproducible random draw of up to 100 URLs per store. One store yielded 42 eligible URLs. A failed page stayed in the log. We never replaced a clean page with a worse example.

![Of 5,942 sampled URLs, 5,693 responses were parsed and 4,387 records retained for field checks.](figures/coverage.png)

We parsed 5,693 responses. On 697, we found no recognized Product record in the initial HTML. Another 586 contained several records, sometimes for variants. After removing 23 repeated page identities, we had 4,387 records for field checks. We set aside 97 records with several distinct descriptions for the main comparison.

## Missing specifications, cut-off descriptions and duplicate copy

![Product data checks by storefront market, including missing identifiers, repeated descriptions, length and dimensions.](figures/signals.png)

**The size was in the name.** We found 134 product names containing three measurements in centimetres or millimetres. In 112 of those records, the product had no direct width, height or depth keys. One folding table listed 76 × 49 × 71.5 cm. A person could see the numbers. A filter looking for a width field would need another source. Never guess which number represents height or whether the figures describe the carton.

**Some descriptions stopped halfway through a word.** On a bed page the structured text ended at “harmonious…” while the page continued “harmoniously blends…”. We found 140 descriptions ending in an ellipsis. For 61 of those, we matched the same opening text to a longer passage in the HTML. Those matches came from 2 storefronts. A preview field is worth checking here.

**Different products sometimes shared the same copy.** We counted 196 of 3,840 descriptions that matched another sampled record in the same shop. Some variants can share useful copy. A description consisting of “Overview Specification Description” deserves a closer look. It reads like navigation labels.

**A currency difference can be intentional.** One UAE storefront returned Saudi riyals in its offer data. Its country selector also showed the UAE with Saudi riyals. We kept that as a review signal. There was no basis to call it a checkout error.

## When page fields become Google and Meta feed issues

We counted 63 product names above 150 characters and 0 descriptions above 5,000. Those are [Google Merchant Center field limits](https://support.google.com/merchants/answer/7052112?hl=en) if a retailer submits those values unchanged. A storefront can send a shorter title through a separate feed.

We also found 109 descriptions shorter than 30 characters, below [Meta’s recommended range](https://www.facebook.com/business/tools/shops/catalog-data). We had no access to merchant accounts. We cannot infer a rejection, lost sale or missing AI citation from a page field.

## The first place I’d look is the product editor

Imagine opening the coffee table in the admin panel. The editor has entered the material, the measurements and a useful paragraph about care. The product page looks good. Then you open the structured data and find the title twice.

In that situation, asking the editor to write better copy wastes everyone’s time. I’d ask the developer to show me which field supplies the description. If the template takes the title whenever a short summary is empty, one line of code can undo a whole afternoon of catalogue work.

At Dynamic ORD, we’ve worked on product and catalogue workflows for clients including [BigSale Lebanon](https://bigsalelb.com/), [Delta Men’s Wear](https://deltamenswear.com/), [Dandashi Perfumes](https://dandashiperfumes.com/) and [Revive WoodWork](https://revivelb.site/). These are examples from our client work, separate from the 60 storefronts in this study. Each client decides how much detail their team can maintain.

Our default is to guide the person entering a product through the checks for its intended uses. We make a field optional or allow an administrator to publish past a warning only when the client requests that flexibility. A shop may want its team to spend more time on bestsellers and publish a smaller set of verified details for the rest.

That decision belongs to the shop. Google and Meta still apply their own rules. A warning we allow someone to override in the shop cannot make an incomplete submission eligible elsewhere.

## 18 practices for a better product page, starting in the admin panel

### Give the catalogue team a faster way to get it right

**1. Start with the category.** The first choice should change the form. A shirt needs a size system and fit. A perfume needs volume and concentration. A coffee table needs assembled dimensions and materials. Hide irrelevant fields so editors can see what matters.

**2. Give every measurement a label and a unit.** Ask for width, depth and height separately. Put the carton dimensions in a shipping section. Show a labelled preview beside the inputs so the editor can spot a table that suddenly appears three metres tall.

**3. Separate draft, storefront and channel readiness.** Let an editor save an incomplete draft. Before publication, show which checks passed for the store, Google and Meta. If the store can sell the item but a required feed field is missing, hold that export and explain why.

**4. Tell editors exactly how to fix a warning.** A counter that turns red at 151 characters leaves the editor guessing. A better message reads, “The Google title is 163 characters. Shorten it by 13. Keep the model and size.” Link the message to the field and keep the original copy intact. [Accessible form feedback](https://www.w3.org/WAI/tutorials/forms/notifications/) also helps people using keyboards and screen readers.

**5. Give override rights to named roles.** Let contributors enter data, reviewers approve it and designated administrators apply client-approved exceptions. Check those permissions on the server. Record the field, previous value, reason, approver and date so a future editor can tell an exception from an oversight.

**6. Make the backlog useful.** Let the team filter by missing field, campaign, stock and sales priority. A buyer preparing a weekend promotion should be able to find every in-stock item in that promotion without a usable description. Give deferred items an owner and a review date.

### Keep one verified record consistent across the site

**7. Apply the same checks to every way data enters.** A spreadsheet import can introduce thousands of errors in seconds. Run the same server-side rules for forms, imports and API writes. Preview the affected rows, report errors by SKU and let the editor correct just those rows.

**8. Keep the full description separate from the teaser.** Shorten text for a card at display time. Map the approved full description to the product page and its markup. Add a test with a sentence longer than the card limit and check that its final words survive the export. That test catches the kind of mid-word cutoff we saw on the bed page.

**9. Protect product identity.** Give each sellable variant a stable internal ID. Check that a supplier import updates the intended SKU. Preserve leading zeros in barcodes and validate the check digit where applicable. Leave an unknown GTIN unresolved rather than filling it with an internal code.

**10. Make a shared link open the right variant.** Send someone a link to a navy shirt in size L. Open it in a fresh browser. The selected size, image, price, availability and basket item should all agree. Use [Google’s product variant guidance](https://developers.google.com/search/docs/appearance/structured-data/product-variants) to connect variants with ProductGroup and choose a canonical strategy that fits the site.

**11. Build the page and its structured data from the same facts.** Render the selected offer and product details in the initial HTML where possible. Generate JSON-LD with a serializer that safely escapes content for an HTML script element. Test a product with quotation marks, Arabic text and a sale price. Compare the parsed values with what the shopper sees.

**12. Test what gets published.** When a promotion ends, refresh the product page, category card, cached offer and outgoing feed. Check the live URL and the next feed export for the same SKU and currency. Run the [Rich Results Test](https://search.google.com/test/rich-results) for markup issues and check the merchant dashboard separately for processing errors.

### Help the shopper make a decision

Search experience optimization, or SXO, starts with the promise made in a search result. Someone who clicks a table advertised as 80 cm wide should be able to confirm that measurement, compare alternatives and buy the right version without opening a support chat.

**13. Put the deciding fact beside the buying controls.** On a furniture page, show assembled size near the price and a diagram that labels each side. On a perfume page, keep the selected volume and concentration visible when the buyer switches bottles. A customer should never have to infer those details from a photograph.

**14. Make filters understand the units.** Store a normalized measurement for search and keep the supplier’s original value for reference. A table listed as 0.8 m wide should appear when someone filters for widths up to 80 cm. Test the boundary with products just below, exactly at and just above 80 cm.

**15. Make comparison possible on a phone.** Use the same labels and row order across products in a category. Keep width aligned with width as shoppers compare two tables. Say “Measurement unavailable” for a missing value. A zero would imply someone measured it.

**16. Give each language a usable path to purchase.** Test Arabic and English searches with the terms customers actually use. Switching languages should keep the chosen variant. Check right-to-left layouts with mixed model numbers and units, and use reciprocal hreflang links for equivalent localized pages.

**17. Design for slow connections and keyboard users.** Size images for the screen, reserve their space and load the main product image promptly. Give colour swatches text labels and visible keyboard focus. Announce a price or stock change when a shopper selects a different variant.

**18. Explain the cost and the next step before checkout.** Show the delivery estimate, assembly fee and return conditions for the selected location. For made-to-measure furniture, say which measurements a quote requires. For an unavailable size, offer an alert or an in-stock alternative without silently changing the selection.

## How I’d apply G.A.I.T.H and RANKS to the coffee table

At Dynamic ORD, we use [RANKS](https://dynamicord.com/ranks) to put the G.A.I.T.H Framework™ into practice. Here’s how I’d take that 37-character description through the five steps.

**Relevance.** Start with “Will it fit?” Intent Mapping turns that question into a request for assembled width, depth, height and units. I’d ask the store which questions its sales team answers most often before deciding what else belongs beside the price.

**Authority.** Check the supplier sheet against the selected finish and model. Generative Intelligence can help compare records and highlight conflicting figures. A person needs to resolve those conflicts. Human Psychology comes into play when we show the buyer a dimensioned diagram they can check against their own room.

**Navigation.** Open the selected variant from a category filter, a search result and a shared link. Technical Precision means each route leads to the intended item, with a consistent canonical reference, visible details, structured data and channel exports.

**Keywords.** Keep the model and distinguishing details in the name. Use the description to explain fit, materials and care in the shopper’s language. We don’t know the material of that particular table from the record we reviewed. I’d leave it unconfirmed until the supplier provides it.

**Success.** Use Analytics Integration to rerun the same checks on the same IDs. Track how many title-only descriptions remain and whether merchant diagnostics clear. Then follow searches with no results, filter use, size-related support questions and returns. Track clicks, citations and orders separately. A cleaner feed alone cannot tell us whether customers made better decisions.

That’s the repair plan I’d propose for this example. We made no changes to the stores in the study.

## What I’d ask a retail team to do on Monday

Pick one product that sells well and one that generates questions. Open the editor, the live page, the structured data and the outgoing feed side by side. Follow one fact through all four, starting with a measurement or the selected size.

If it’s missing in the editor, improve the form. If it disappears between the editor and the page, fix the mapping. If it reaches the page but a shopper still can’t filter by it, fix the search index. Those are three different jobs. The same complaint can lead to any one of them.

Once the team has fixed the first two products, rerun the check on every item using that template. That’s where the concentration we saw in this study becomes useful.

## How to check the catalogue and search results

The [catalogue research files and methodology](https://github.com/Ghaith-Abdullah/gulf-product-data-study) include the selection rules, URL hashes, observation rows and chart calculations. The results apply to this sample. They cannot tell us how often the problem occurs across every retailer in a country.

On 24 December 2026, we repeated each query once and recorded the first ten source URLs in order. We combined each of four phrases (“kitchenware household supplies tools”, “furniture shop”, “home decor bedding shop” and “consumer electronics mobiles retail”) with “buy online”, then “Doha Qatar”, “Riyadh Saudi Arabia” or “Abu Dhabi UAE”, followed by “local stores”. The city was part of the query. We did not simulate a shopper’s location.

We matched the website hostname, ignoring a leading “www.”, and required the search market to match the storefront market. Of 120 results, 44 matched across 11 searches. For each storefront we kept its best position. Search results can change, and we used some of these same searches to build the sample, so the counts cannot estimate market share or visibility across the Gulf.

For a closer look at how search engines find regional pages, see our [audit of Arabic sitemaps, hreflang and canonical URLs](https://blog.ghayth-abdallah.com/blog/arabic-hreflang-sitemaps-middle-east).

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

### Can an administrator publish a product with missing details?

Only where the client has agreed to that exception and the administrator has permission. Show the missing field and its consequences before publication. If a channel requires the value, keep the product out of that export until the issue is resolved.

### How can a small team improve a large catalogue?

Start with the templates that affect the most products. Then prioritize items with high sales, frequent returns or an upcoming campaign. Give the remaining records a review date so an optional field does not become a permanent blind spot.

### What does it mean when a store appeared first?

A page from that storefront was the first source returned for one of our 12 web searches. The page could be a homepage, category or other page. We did not track Google positions or measure where individual products ranked.
