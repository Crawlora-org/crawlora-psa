# Crawlora PSA Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `24`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| psa | `psa.autographfacts_categories` | `psa-autographfacts-categories` | `GET /psa/autographfacts/categories` | none | `ApiKeyAuth` | `PsaAutographfactsCategoriesResponse` |  |
| psa | `psa.autographfacts_gallery` | `psa-autographfacts-gallery` | `GET /psa/autographfacts/gallery` | `subject_id` (query String required) | `ApiKeyAuth` | `PsaAutographfactsGalleryResponse` |  |
| psa | `psa.autographfacts_subject` | `psa-autographfacts-subject` | `GET /psa/autographfacts/subject` | `subject_id` (query String required) | `ApiKeyAuth` | `PsaAutographfactsSubjectResponse` |  |
| psa | `psa.autographfacts_subjects` | `psa-autographfacts-subjects` | `GET /psa/autographfacts/subjects` | `category_id` (query i64 required) | `ApiKeyAuth` | `PsaAutographfactsSubjectsResponse` |  |
| psa | `psa.cardfacts_card` | `psa-cardfacts-card` | `GET /psa/cardfacts/card` | `card_id` (query String required) | `ApiKeyAuth` | `PsaCardfactsCardResponse` |  |
| psa | `psa.cardfacts_categories` | `psa-cardfacts-categories` | `GET /psa/cardfacts/categories` | none | `ApiKeyAuth` | `PsaCardfactsCategoriesResponse` |  |
| psa | `psa.cardfacts_checklist` | `psa-cardfacts-checklist` | `GET /psa/cardfacts/checklist` | `set_id` (query String required) | `ApiKeyAuth` | `PsaCardfactsChecklistResponse` |  |
| psa | `psa.cardfacts_population` | `psa-cardfacts-population` | `GET /psa/cardfacts/population` | `id` (query String required) | `ApiKeyAuth` | `PsaCardfactsPopulationResponse` |  |
| psa | `psa.cardfacts_sets` | `psa-cardfacts-sets` | `GET /psa/cardfacts/sets` | `category_id` (query i64 required) | `ApiKeyAuth` | `PsaCardfactsSetsResponse` |  |
| psa | `psa.cert_lookup` | `psa-cert-lookup` | `GET /psa/cert-lookup` | `cert_number` (query String required) | `ApiKeyAuth` | `PsaCertLookupResponse` |  |
| psa | `psa.price_guide_categories` | `psa-price-guide-categories` | `GET /psa/price-guide/categories` | none | `ApiKeyAuth` | `PsaPriceGuideCategoriesResponse` |  |
| psa | `psa.price_guide_search` | `psa-price-guide-search` | `GET /psa/price-guide/search` | `query` (query String required)<br>`page` (query i64)<br>`page_size` (query i64) | `ApiKeyAuth` | `PsaPriceGuideSearchResponse` |  |
| psa | `psa.price_guide_set` | `psa-price-guide-set` | `GET /psa/price-guide/set` | `category_path` (query String required)<br>`set_path` (query String required)<br>`set_id` (query String required) | `ApiKeyAuth` | `PsaPriceGuideSetResponse` |  |
| psa | `psa.price_guide_sets` | `psa-price-guide-sets` | `GET /psa/price-guide/sets` | `query` (query String required)<br>`category_path` (query String enum{baseball-card-values, basketball-card-values, boxing-card-values, football-card-values, golf-card-values, hockey-card-values, soccer-card-values, non-sports-tcg-card-values, racing-card-values, sports-ticket-values, tennis-card-values, unopened-pack-values, presidential-autograph-values, sports-autograph-values, game-used-bat-values, graded-baseball-values})<br>`page` (query i64)<br>`page_size` (query i64) | `ApiKeyAuth` | `PsaPriceGuideSetsResponse` |  |
| psa | `psa.probatfacts_categories` | `psa-probatfacts-categories` | `GET /psa/probatfacts/categories` | none | `ApiKeyAuth` | `PsaProbatfactsCategoriesResponse` |  |
| psa | `psa.probatfacts_gallery` | `psa-probatfacts-gallery` | `GET /psa/probatfacts/gallery` | `subject_id` (query String required) | `ApiKeyAuth` | `PsaProbatfactsGalleryResponse` |  |
| psa | `psa.probatfacts_subject` | `psa-probatfacts-subject` | `GET /psa/probatfacts/subject` | `subject_id` (query String required) | `ApiKeyAuth` | `PsaProbatfactsSubjectResponse` |  |
| psa | `psa.probatfacts_subjects` | `psa-probatfacts-subjects` | `GET /psa/probatfacts/subjects` | `category_id` (query i64 required) | `ApiKeyAuth` | `PsaProbatfactsSubjectsResponse` |  |
| psa | `psa.ticketfacts_categories` | `psa-ticketfacts-categories` | `GET /psa/ticketfacts/categories` | none | `ApiKeyAuth` | `PsaTicketfactsCategoriesResponse` |  |
| psa | `psa.ticketfacts_gallery` | `psa-ticketfacts-gallery` | `GET /psa/ticketfacts/gallery` | `subject_id` (query String required) | `ApiKeyAuth` | `PsaTicketfactsGalleryResponse` |  |
| psa | `psa.ticketfacts_population` | `psa-ticketfacts-population` | `GET /psa/ticketfacts/population` | `id` (query String required) | `ApiKeyAuth` | `PsaTicketfactsPopulationResponse` |  |
| psa | `psa.ticketfacts_prices` | `psa-ticketfacts-prices` | `GET /psa/ticketfacts/prices` | `id` (query String required) | `ApiKeyAuth` | `PsaTicketfactsPricesResponse` |  |
| psa | `psa.ticketfacts_subject` | `psa-ticketfacts-subject` | `GET /psa/ticketfacts/subject` | `subject_id` (query String required) | `ApiKeyAuth` | `PsaTicketfactsSubjectResponse` |  |
| psa | `psa.ticketfacts_subjects` | `psa-ticketfacts-subjects` | `GET /psa/ticketfacts/subjects` | `category_id` (query i64 required) | `ApiKeyAuth` | `PsaTicketfactsSubjectsResponse` |  |
