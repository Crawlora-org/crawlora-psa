# PSA clients for Crawlora

Official Crawlora client packages for the hosted PSA API. Access 24 API endpoints covering certification, population reports, card prices, checklists, autographs, bats, and tickets from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape PSA locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by PSA or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=psa-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=psa-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=psa-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=psa-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/psa`](javascript/README.md)
- Python: [`crawlora-psa`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-psa`](go.mod)
- Ruby: [`crawlora-psa`](ruby/README.md)
- Java: [`net.crawlora:crawlora-psa:0.1.0`](java/README.md)
- PHP: [`crawlora/psa`](php/README.md)
- Rust: [`crawlora-psa`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=psa-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=psa-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=psa-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 24 selected public PSA API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/psa/autographfacts/categories` | `psa-autographfacts-categories` | List PSA AutographFacts categories |
| `GET` | `/psa/autographfacts/gallery` | `psa-autographfacts-gallery` | Get a PSA AutographFacts subject's exemplar image gallery |
| `GET` | `/psa/autographfacts/subject` | `psa-autographfacts-subject` | Get a PSA AutographFacts subject's profile and price guide |
| `GET` | `/psa/autographfacts/subjects` | `psa-autographfacts-subjects` | List PSA AutographFacts subjects in a category |
| `GET` | `/psa/cardfacts/card` | `psa-cardfacts-card` | Get a PSA CardFacts card's full reference record |
| `GET` | `/psa/cardfacts/categories` | `psa-cardfacts-categories` | List PSA CardFacts categories |
| `GET` | `/psa/cardfacts/checklist` | `psa-cardfacts-checklist` | Get a PSA CardFacts set's card checklist |
| `GET` | `/psa/cardfacts/population` | `psa-cardfacts-population` | Get a PSA CardFacts card's grade-by-grade population census |
| `GET` | `/psa/cardfacts/sets` | `psa-cardfacts-sets` | List PSA CardFacts sets in a category |
| `GET` | `/psa/cert-lookup` | `psa-cert-lookup` | Verify a PSA certification number |
| `GET` | `/psa/price-guide/categories` | `psa-price-guide-categories` | List PSA Price Guide categories |
| `GET` | `/psa/price-guide/search` | `psa-price-guide-search` | Search PSA Price Guide |
| `GET` | `/psa/price-guide/set` | `psa-price-guide-set` | Get a PSA Price Guide set's price table |
| `GET` | `/psa/price-guide/sets` | `psa-price-guide-sets` | Search PSA Price Guide set names |
| `GET` | `/psa/probatfacts/categories` | `psa-probatfacts-categories` | List PSA ProBatFacts categories |
| `GET` | `/psa/probatfacts/gallery` | `psa-probatfacts-gallery` | Get a PSA ProBatFacts player's exemplar image gallery |
| `GET` | `/psa/probatfacts/subject` | `psa-probatfacts-subject` | Get a PSA ProBatFacts player's bat-authentication reference page |
| `GET` | `/psa/probatfacts/subjects` | `psa-probatfacts-subjects` | List PSA ProBatFacts subjects in a category |
| `GET` | `/psa/ticketfacts/categories` | `psa-ticketfacts-categories` | List PSA TicketFacts categories |
| `GET` | `/psa/ticketfacts/gallery` | `psa-ticketfacts-gallery` | Get a PSA TicketFacts event's exemplar image gallery |
| `GET` | `/psa/ticketfacts/population` | `psa-ticketfacts-population` | Get a PSA TicketFacts event's grade-by-grade population census |
| `GET` | `/psa/ticketfacts/prices` | `psa-ticketfacts-prices` | Get a PSA TicketFacts event's grade-by-grade price chart |
| `GET` | `/psa/ticketfacts/subject` | `psa-ticketfacts-subject` | Get a PSA TicketFacts event's ticket reference page |
| `GET` | `/psa/ticketfacts/subjects` | `psa-ticketfacts-subjects` | List PSA TicketFacts subjects in a category |

## License

MIT. See [LICENSE](LICENSE).
