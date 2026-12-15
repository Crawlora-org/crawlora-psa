# Crawlora PSA API client for PHP (`crawlora/psa`)

This PHP package calls Crawlora's hosted PSA API at `https://api.crawlora.net/api/v1`. It exposes 24 endpoints covering certification, population reports, card prices, checklists, autographs, bats, and tickets. It does not call or scrape PSA directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=psa-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=psa-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=psa-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=psa-php-pricing)

## Install

```sh
composer require crawlora/psa
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=psa-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=psa-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Psa\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("psa-price-guide-categories", []);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 24 API operations.

## Supported PSA API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-psa/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=psa-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=psa-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-psa). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-psa/blob/main/docs/usage.md).
