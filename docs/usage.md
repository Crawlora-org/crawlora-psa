# PSA API endpoint reference and client usage

This reference lists all 24 public PSA API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/psa`, `crawlora-psa`, and `crawlora-psa` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape PSA locally; Crawlora is independent from and not endorsed by PSA or its owners.

The package tracks the public API contract revision `sha256:29bb029ad92a3c0d0c918ecc06721c4cfd0c4a0806469317049e12ee65688d43` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `psa`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `autographfactsCategories` | `autographfacts_categories` | `psa.autographfacts_categories` | `GET /psa/autographfacts/categories` | — | List PSA AutographFacts categories |
| `autographfactsGallery` | `autographfacts_gallery` | `psa.autographfacts_gallery` | `GET /psa/autographfacts/gallery` | `subject_id` (query, required) | Get a PSA AutographFacts subject's exemplar image gallery |
| `autographfactsSubject` | `autographfacts_subject` | `psa.autographfacts_subject` | `GET /psa/autographfacts/subject` | `subject_id` (query, required) | Get a PSA AutographFacts subject's profile and price guide |
| `autographfactsSubjects` | `autographfacts_subjects` | `psa.autographfacts_subjects` | `GET /psa/autographfacts/subjects` | `category_id` (query, required) | List PSA AutographFacts subjects in a category |
| `cardfactsCard` | `cardfacts_card` | `psa.cardfacts_card` | `GET /psa/cardfacts/card` | `card_id` (query, required) | Get a PSA CardFacts card's full reference record |
| `cardfactsCategories` | `cardfacts_categories` | `psa.cardfacts_categories` | `GET /psa/cardfacts/categories` | — | List PSA CardFacts categories |
| `cardfactsChecklist` | `cardfacts_checklist` | `psa.cardfacts_checklist` | `GET /psa/cardfacts/checklist` | `set_id` (query, required) | Get a PSA CardFacts set's card checklist |
| `cardfactsPopulation` | `cardfacts_population` | `psa.cardfacts_population` | `GET /psa/cardfacts/population` | `id` (query, required) | Get a PSA CardFacts card's grade-by-grade population census |
| `cardfactsSets` | `cardfacts_sets` | `psa.cardfacts_sets` | `GET /psa/cardfacts/sets` | `category_id` (query, required) | List PSA CardFacts sets in a category |
| `certLookup` | `cert_lookup` | `psa.cert_lookup` | `GET /psa/cert-lookup` | `cert_number` (query, required) | Verify a PSA certification number |
| `priceGuideCategories` | `price_guide_categories` | `psa.price_guide_categories` | `GET /psa/price-guide/categories` | — | List PSA Price Guide categories |
| `priceGuideSearch` | `price_guide_search` | `psa.price_guide_search` | `GET /psa/price-guide/search` | `query` (query, required), `page` (query, optional), `page_size` (query, optional) | Search PSA Price Guide |
| `priceGuideSet` | `price_guide_set` | `psa.price_guide_set` | `GET /psa/price-guide/set` | `category_path` (query, required), `set_path` (query, required), `set_id` (query, required) | Get a PSA Price Guide set's price table |
| `priceGuideSets` | `price_guide_sets` | `psa.price_guide_sets` | `GET /psa/price-guide/sets` | `query` (query, required), `category_path` (query, optional; values: `baseball-card-values`, `basketball-card-values`, `boxing-card-values`, `football-card-values`, `golf-card-values`, `hockey-card-values`, `soccer-card-values`, `non-sports-tcg-card-values`, `racing-card-values`, `sports-ticket-values`, `tennis-card-values`, `unopened-pack-values`, `presidential-autograph-values`, `sports-autograph-values`, `game-used-bat-values`, `graded-baseball-values`), `page` (query, optional), `page_size` (query, optional) | Search PSA Price Guide set names |
| `probatfactsCategories` | `probatfacts_categories` | `psa.probatfacts_categories` | `GET /psa/probatfacts/categories` | — | List PSA ProBatFacts categories |
| `probatfactsGallery` | `probatfacts_gallery` | `psa.probatfacts_gallery` | `GET /psa/probatfacts/gallery` | `subject_id` (query, required) | Get a PSA ProBatFacts player's exemplar image gallery |
| `probatfactsSubject` | `probatfacts_subject` | `psa.probatfacts_subject` | `GET /psa/probatfacts/subject` | `subject_id` (query, required) | Get a PSA ProBatFacts player's bat-authentication reference page |
| `probatfactsSubjects` | `probatfacts_subjects` | `psa.probatfacts_subjects` | `GET /psa/probatfacts/subjects` | `category_id` (query, required) | List PSA ProBatFacts subjects in a category |
| `ticketfactsCategories` | `ticketfacts_categories` | `psa.ticketfacts_categories` | `GET /psa/ticketfacts/categories` | — | List PSA TicketFacts categories |
| `ticketfactsGallery` | `ticketfacts_gallery` | `psa.ticketfacts_gallery` | `GET /psa/ticketfacts/gallery` | `subject_id` (query, required) | Get a PSA TicketFacts event's exemplar image gallery |
| `ticketfactsPopulation` | `ticketfacts_population` | `psa.ticketfacts_population` | `GET /psa/ticketfacts/population` | `id` (query, required) | Get a PSA TicketFacts event's grade-by-grade population census |
| `ticketfactsPrices` | `ticketfacts_prices` | `psa.ticketfacts_prices` | `GET /psa/ticketfacts/prices` | `id` (query, required) | Get a PSA TicketFacts event's grade-by-grade price chart |
| `ticketfactsSubject` | `ticketfacts_subject` | `psa.ticketfacts_subject` | `GET /psa/ticketfacts/subject` | `subject_id` (query, required) | Get a PSA TicketFacts event's ticket reference page |
| `ticketfactsSubjects` | `ticketfacts_subjects` | `psa.ticketfacts_subjects` | `GET /psa/ticketfacts/subjects` | `category_id` (query, required) | List PSA TicketFacts subjects in a category |

## Client forms

- JavaScript: import `PSAClient` (also exported as `Client`) from `@crawlora-org/psa`; use `new PSAClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `PSAClient` (also exported as `Client`) from `crawlora_psa`; use `with PSAClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncPSAClient`, used with `async with` and `await`.
- Rust: add `crawlora-psa` with Cargo; import `Client` and the generated operation parameter struct, then call `client.psa.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-psa/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
