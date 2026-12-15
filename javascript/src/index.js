import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class PSAClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-psa-js/0.1.0" });
    this["autographfactsCategories"] = (...args) => this.request("psa-autographfacts-categories", ...args);
    this["autographfactsGallery"] = (...args) => this.request("psa-autographfacts-gallery", ...args);
    this["autographfactsSubject"] = (...args) => this.request("psa-autographfacts-subject", ...args);
    this["autographfactsSubjects"] = (...args) => this.request("psa-autographfacts-subjects", ...args);
    this["cardfactsCard"] = (...args) => this.request("psa-cardfacts-card", ...args);
    this["cardfactsCategories"] = (...args) => this.request("psa-cardfacts-categories", ...args);
    this["cardfactsChecklist"] = (...args) => this.request("psa-cardfacts-checklist", ...args);
    this["cardfactsPopulation"] = (...args) => this.request("psa-cardfacts-population", ...args);
    this["cardfactsSets"] = (...args) => this.request("psa-cardfacts-sets", ...args);
    this["certLookup"] = (...args) => this.request("psa-cert-lookup", ...args);
    this["priceGuideCategories"] = (...args) => this.request("psa-price-guide-categories", ...args);
    this["priceGuideSearch"] = (...args) => this.request("psa-price-guide-search", ...args);
    this["priceGuideSet"] = (...args) => this.request("psa-price-guide-set", ...args);
    this["priceGuideSets"] = (...args) => this.request("psa-price-guide-sets", ...args);
    this["probatfactsCategories"] = (...args) => this.request("psa-probatfacts-categories", ...args);
    this["probatfactsGallery"] = (...args) => this.request("psa-probatfacts-gallery", ...args);
    this["probatfactsSubject"] = (...args) => this.request("psa-probatfacts-subject", ...args);
    this["probatfactsSubjects"] = (...args) => this.request("psa-probatfacts-subjects", ...args);
    this["ticketfactsCategories"] = (...args) => this.request("psa-ticketfacts-categories", ...args);
    this["ticketfactsGallery"] = (...args) => this.request("psa-ticketfacts-gallery", ...args);
    this["ticketfactsPopulation"] = (...args) => this.request("psa-ticketfacts-population", ...args);
    this["ticketfactsPrices"] = (...args) => this.request("psa-ticketfacts-prices", ...args);
    this["ticketfactsSubject"] = (...args) => this.request("psa-ticketfacts-subject", ...args);
    this["ticketfactsSubjects"] = (...args) => this.request("psa-ticketfacts-subjects", ...args);
  }
}

export { PSAClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default PSAClient;
