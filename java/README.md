# Crawlora PSA API client for Java

The official Java client for Crawlora's hosted PSA API. It exposes 24 endpoints covering certification, population reports, card prices, checklists, autographs, bats, and tickets. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=psa-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=psa-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=psa-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=psa-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-psa</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=psa-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=psa-java-console) to get an API key.

```java
import net.crawlora.psa.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.priceGuideCategories(Map.of());
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported PSA API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-psa/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=psa-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-psa)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=psa-java-api-docs)
