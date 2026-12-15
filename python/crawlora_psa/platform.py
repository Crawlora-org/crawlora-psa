"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class PSAClient(CrawloraClient):
    """Synchronous PSA API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-psa-python/0.1.0')
        super().__init__(*args, **kwargs)

    def autographfacts_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('psa-autographfacts-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    def autographfacts_gallery(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('psa-autographfacts-gallery', params, response_type=response_type, timeout=timeout, headers=headers)

    def autographfacts_subject(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('psa-autographfacts-subject', params, response_type=response_type, timeout=timeout, headers=headers)

    def autographfacts_subjects(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('psa-autographfacts-subjects', params, response_type=response_type, timeout=timeout, headers=headers)

    def cardfacts_card(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('psa-cardfacts-card', params, response_type=response_type, timeout=timeout, headers=headers)

    def cardfacts_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('psa-cardfacts-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    def cardfacts_checklist(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('psa-cardfacts-checklist', params, response_type=response_type, timeout=timeout, headers=headers)

    def cardfacts_population(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('psa-cardfacts-population', params, response_type=response_type, timeout=timeout, headers=headers)

    def cardfacts_sets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('psa-cardfacts-sets', params, response_type=response_type, timeout=timeout, headers=headers)

    def cert_lookup(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('psa-cert-lookup', params, response_type=response_type, timeout=timeout, headers=headers)

    def price_guide_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('psa-price-guide-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    def price_guide_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('psa-price-guide-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def price_guide_set(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('psa-price-guide-set', params, response_type=response_type, timeout=timeout, headers=headers)

    def price_guide_sets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('psa-price-guide-sets', params, response_type=response_type, timeout=timeout, headers=headers)

    def probatfacts_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('psa-probatfacts-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    def probatfacts_gallery(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('psa-probatfacts-gallery', params, response_type=response_type, timeout=timeout, headers=headers)

    def probatfacts_subject(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('psa-probatfacts-subject', params, response_type=response_type, timeout=timeout, headers=headers)

    def probatfacts_subjects(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('psa-probatfacts-subjects', params, response_type=response_type, timeout=timeout, headers=headers)

    def ticketfacts_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('psa-ticketfacts-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    def ticketfacts_gallery(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('psa-ticketfacts-gallery', params, response_type=response_type, timeout=timeout, headers=headers)

    def ticketfacts_population(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('psa-ticketfacts-population', params, response_type=response_type, timeout=timeout, headers=headers)

    def ticketfacts_prices(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('psa-ticketfacts-prices', params, response_type=response_type, timeout=timeout, headers=headers)

    def ticketfacts_subject(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('psa-ticketfacts-subject', params, response_type=response_type, timeout=timeout, headers=headers)

    def ticketfacts_subjects(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('psa-ticketfacts-subjects', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncPSAClient(AsyncCrawloraClient):
    """Asynchronous PSA API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-psa-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def autographfacts_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('psa-autographfacts-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    async def autographfacts_gallery(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('psa-autographfacts-gallery', params, response_type=response_type, timeout=timeout, headers=headers)

    async def autographfacts_subject(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('psa-autographfacts-subject', params, response_type=response_type, timeout=timeout, headers=headers)

    async def autographfacts_subjects(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('psa-autographfacts-subjects', params, response_type=response_type, timeout=timeout, headers=headers)

    async def cardfacts_card(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('psa-cardfacts-card', params, response_type=response_type, timeout=timeout, headers=headers)

    async def cardfacts_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('psa-cardfacts-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    async def cardfacts_checklist(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('psa-cardfacts-checklist', params, response_type=response_type, timeout=timeout, headers=headers)

    async def cardfacts_population(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('psa-cardfacts-population', params, response_type=response_type, timeout=timeout, headers=headers)

    async def cardfacts_sets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('psa-cardfacts-sets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def cert_lookup(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('psa-cert-lookup', params, response_type=response_type, timeout=timeout, headers=headers)

    async def price_guide_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('psa-price-guide-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    async def price_guide_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('psa-price-guide-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def price_guide_set(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('psa-price-guide-set', params, response_type=response_type, timeout=timeout, headers=headers)

    async def price_guide_sets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('psa-price-guide-sets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def probatfacts_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('psa-probatfacts-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    async def probatfacts_gallery(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('psa-probatfacts-gallery', params, response_type=response_type, timeout=timeout, headers=headers)

    async def probatfacts_subject(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('psa-probatfacts-subject', params, response_type=response_type, timeout=timeout, headers=headers)

    async def probatfacts_subjects(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('psa-probatfacts-subjects', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ticketfacts_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('psa-ticketfacts-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ticketfacts_gallery(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('psa-ticketfacts-gallery', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ticketfacts_population(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('psa-ticketfacts-population', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ticketfacts_prices(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('psa-ticketfacts-prices', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ticketfacts_subject(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('psa-ticketfacts-subject', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ticketfacts_subjects(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('psa-ticketfacts-subjects', params, response_type=response_type, timeout=timeout, headers=headers)
