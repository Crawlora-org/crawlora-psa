# Crawlora PSA JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `24`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| psa | `psa.autographfactsCategories` | `psa-autographfacts-categories` | `GET /psa/autographfacts/categories` | none | `ApiKeyAuth` | `PsaAutographfactsCategoriesResponse` |  |
| psa | `psa.autographfactsGallery` | `psa-autographfacts-gallery` | `GET /psa/autographfacts/gallery` | `subject_id` (query string required) | `ApiKeyAuth` | `PsaAutographfactsGalleryResponse` |  |
| psa | `psa.autographfactsSubject` | `psa-autographfacts-subject` | `GET /psa/autographfacts/subject` | `subject_id` (query string required) | `ApiKeyAuth` | `PsaAutographfactsSubjectResponse` |  |
| psa | `psa.autographfactsSubjects` | `psa-autographfacts-subjects` | `GET /psa/autographfacts/subjects` | `category_id` (query number required) | `ApiKeyAuth` | `PsaAutographfactsSubjectsResponse` |  |
| psa | `psa.cardfactsCard` | `psa-cardfacts-card` | `GET /psa/cardfacts/card` | `card_id` (query string required) | `ApiKeyAuth` | `PsaCardfactsCardResponse` |  |
| psa | `psa.cardfactsCategories` | `psa-cardfacts-categories` | `GET /psa/cardfacts/categories` | none | `ApiKeyAuth` | `PsaCardfactsCategoriesResponse` |  |
| psa | `psa.cardfactsChecklist` | `psa-cardfacts-checklist` | `GET /psa/cardfacts/checklist` | `set_id` (query string required) | `ApiKeyAuth` | `PsaCardfactsChecklistResponse` |  |
| psa | `psa.cardfactsPopulation` | `psa-cardfacts-population` | `GET /psa/cardfacts/population` | `id` (query string required) | `ApiKeyAuth` | `PsaCardfactsPopulationResponse` |  |
| psa | `psa.cardfactsSets` | `psa-cardfacts-sets` | `GET /psa/cardfacts/sets` | `category_id` (query number required) | `ApiKeyAuth` | `PsaCardfactsSetsResponse` |  |
| psa | `psa.certLookup` | `psa-cert-lookup` | `GET /psa/cert-lookup` | `cert_number` (query string required) | `ApiKeyAuth` | `PsaCertLookupResponse` |  |
| psa | `psa.priceGuideCategories` | `psa-price-guide-categories` | `GET /psa/price-guide/categories` | none | `ApiKeyAuth` | `PsaPriceGuideCategoriesResponse` |  |
| psa | `psa.priceGuideSearch` | `psa-price-guide-search` | `GET /psa/price-guide/search` | `query` (query string required)<br>`page` (query number)<br>`page_size` (query number) | `ApiKeyAuth` | `PsaPriceGuideSearchResponse` |  |
| psa | `psa.priceGuideSet` | `psa-price-guide-set` | `GET /psa/price-guide/set` | `category_path` (query string required)<br>`set_path` (query string required)<br>`set_id` (query string required) | `ApiKeyAuth` | `PsaPriceGuideSetResponse` |  |
| psa | `psa.priceGuideSets` | `psa-price-guide-sets` | `GET /psa/price-guide/sets` | `query` (query string required)<br>`category_path` (query "baseball-card-values" \| "basketball-card-values" \| "boxing-card-values" \| "football-card-values" \| "golf-card-values" \| "hockey-card-values" \| "soccer-card-values" \| "non-sports-tcg-card-values" \| "racing-card-values" \| "sports-ticket-values" \| "tennis-card-values" \| "unopened-pack-values" \| "presidential-autograph-values" \| "sports-autograph-values" \| "game-used-bat-values" \| "graded-baseball-values")<br>`page` (query number)<br>`page_size` (query number) | `ApiKeyAuth` | `PsaPriceGuideSetsResponse` |  |
| psa | `psa.probatfactsCategories` | `psa-probatfacts-categories` | `GET /psa/probatfacts/categories` | none | `ApiKeyAuth` | `PsaProbatfactsCategoriesResponse` |  |
| psa | `psa.probatfactsGallery` | `psa-probatfacts-gallery` | `GET /psa/probatfacts/gallery` | `subject_id` (query string required) | `ApiKeyAuth` | `PsaProbatfactsGalleryResponse` |  |
| psa | `psa.probatfactsSubject` | `psa-probatfacts-subject` | `GET /psa/probatfacts/subject` | `subject_id` (query string required) | `ApiKeyAuth` | `PsaProbatfactsSubjectResponse` |  |
| psa | `psa.probatfactsSubjects` | `psa-probatfacts-subjects` | `GET /psa/probatfacts/subjects` | `category_id` (query number required) | `ApiKeyAuth` | `PsaProbatfactsSubjectsResponse` |  |
| psa | `psa.ticketfactsCategories` | `psa-ticketfacts-categories` | `GET /psa/ticketfacts/categories` | none | `ApiKeyAuth` | `PsaTicketfactsCategoriesResponse` |  |
| psa | `psa.ticketfactsGallery` | `psa-ticketfacts-gallery` | `GET /psa/ticketfacts/gallery` | `subject_id` (query string required) | `ApiKeyAuth` | `PsaTicketfactsGalleryResponse` |  |
| psa | `psa.ticketfactsPopulation` | `psa-ticketfacts-population` | `GET /psa/ticketfacts/population` | `id` (query string required) | `ApiKeyAuth` | `PsaTicketfactsPopulationResponse` |  |
| psa | `psa.ticketfactsPrices` | `psa-ticketfacts-prices` | `GET /psa/ticketfacts/prices` | `id` (query string required) | `ApiKeyAuth` | `PsaTicketfactsPricesResponse` |  |
| psa | `psa.ticketfactsSubject` | `psa-ticketfacts-subject` | `GET /psa/ticketfacts/subject` | `subject_id` (query string required) | `ApiKeyAuth` | `PsaTicketfactsSubjectResponse` |  |
| psa | `psa.ticketfactsSubjects` | `psa-ticketfacts-subjects` | `GET /psa/ticketfacts/subjects` | `category_id` (query number required) | `ApiKeyAuth` | `PsaTicketfactsSubjectsResponse` |  |
