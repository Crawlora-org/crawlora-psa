# @crawlora-org/psa — PSA API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted PSA API.
It exposes 24 API endpoints for certification, population reports, card prices, checklists, autographs, bats, and tickets through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=psa-javascript-homepage). It does not run a browser or scrape PSA locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by PSA or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=psa-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=psa-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=psa-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=psa-javascript-pricing)

## Install

```sh
npm install @crawlora-org/psa
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=psa-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=psa-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { PSAClient } from "@crawlora-org/psa";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new PSAClient({ apiKey });
const result1 = await client.priceGuideCategories({});
console.log(result1);
const result2 = await client.cardfactsCategories({});
console.log(result2);
```

The client also exports `Client` as an alias for `PSAClient`. Operation
methods are available directly in camelCase and through the `psa`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-psa/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-psa/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported PSA API endpoints

This package exposes each route below as a direct method and through the `psa` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-psa/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
