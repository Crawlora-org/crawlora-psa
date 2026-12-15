# Crawlora PSA API client for Ruby (`crawlora-psa`)

This Ruby gem calls Crawlora's hosted PSA API at `https://api.crawlora.net/api/v1`. It exposes 24 endpoints covering certification, population reports, card prices, checklists, autographs, bats, and tickets; it does not call or scrape PSA directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=psa-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=psa-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=psa-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=psa-ruby-pricing)

## Install

```ruby
gem "crawlora-psa"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=psa-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=psa-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/psa"

client = Crawlora::Psa::Client.new
result = client.request("psa-price-guide-categories", JSON.parse("{}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 24 API operations.

```ruby
client = Crawlora::Psa::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported PSA API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-psa/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=psa-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=psa-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-psa) for account setup, the API operation reference, and release history.
