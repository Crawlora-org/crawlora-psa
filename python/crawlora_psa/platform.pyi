from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelPsaTicketFactsSubjectsResponseDoc = TypedDict('ModelPsaTicketFactsSubjectsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPsaTicketFactsSubjectsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPsaTicketFactsSubjectsResponse = TypedDict('ModelPsaTicketFactsSubjectsResponse', {
    'category_id': NotRequired[int],
    'category_name': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'subjects': NotRequired[list[ModelPsaTicketFactsSubject]],
}, total=False)

ModelPsaTicketFactsSubject = TypedDict('ModelPsaTicketFactsSubject', {
    'extras': NotRequired[dict[str, Any]],
    'name': NotRequired[str],
    'subject_id': NotRequired[int],
}, total=False)

ModelPsaTicketFactsSubjectResponseDoc = TypedDict('ModelPsaTicketFactsSubjectResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPsaTicketFactsSubjectResult],
    'msg': NotRequired[str],
}, total=False)

ModelPsaTicketFactsSubjectResult = TypedDict('ModelPsaTicketFactsSubjectResult', {
    'name': NotRequired[str],
    'source_url': NotRequired[str],
    'subject_id': NotRequired[str],
    'ticket_profile': NotRequired[str],
}, total=False)

ModelPsaChartTicketPricesResponseDoc = TypedDict('ModelPsaChartTicketPricesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPsaChartTicketPricesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPsaChartTicketPricesResponse = TypedDict('ModelPsaChartTicketPricesResponse', {
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'ticket_types': NotRequired[list[ModelPsaChartTicketPriceType]],
}, total=False)

ModelPsaChartTicketPriceType = TypedDict('ModelPsaChartTicketPriceType', {
    'extras': NotRequired[dict[str, Any]],
    'prices': NotRequired[list[ModelPsaChartTicketPriceGrade]],
    'ticket_type': NotRequired[str],
}, total=False)

ModelPsaChartTicketPriceGrade = TypedDict('ModelPsaChartTicketPriceGrade', {
    'grade': NotRequired[str],
    'price': NotRequired[int],
}, total=False)

ModelPsaChartPopulationResponseDoc = TypedDict('ModelPsaChartPopulationResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPsaChartPopulationResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPsaChartPopulationResponse = TypedDict('ModelPsaChartPopulationResponse', {
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'records': NotRequired[list[ModelPsaChartPopulationRecord]],
}, total=False)

ModelPsaChartPopulationRecord = TypedDict('ModelPsaChartPopulationRecord', {
    'card_name': NotRequired[str],
    'card_number': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'grade_total': NotRequired[int],
    'grades': NotRequired[list[ModelPsaChartGradeCount]],
    'half_grade_total': NotRequired[int],
    'heading_id': NotRequired[int],
    'qualified_total': NotRequired[int],
    'ticket_name': NotRequired[str],
    'total': NotRequired[int],
    'variety': NotRequired[str],
}, total=False)

ModelPsaChartGradeCount = TypedDict('ModelPsaChartGradeCount', {
    'count': NotRequired[int],
    'grade': NotRequired[str],
    'qualified': NotRequired[bool],
}, total=False)

ModelPsaTicketFactsGalleryResponseDoc = TypedDict('ModelPsaTicketFactsGalleryResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPsaTicketFactsGalleryResult],
    'msg': NotRequired[str],
}, total=False)

ModelPsaTicketFactsGalleryResult = TypedDict('ModelPsaTicketFactsGalleryResult', {
    'images': NotRequired[list[ModelPsaTicketFactsGalleryImage]],
    'name': NotRequired[str],
    'source_url': NotRequired[str],
    'subject_id': NotRequired[str],
}, total=False)

ModelPsaTicketFactsGalleryImage = TypedDict('ModelPsaTicketFactsGalleryImage', {
    'caption': NotRequired[str],
    'image_url': NotRequired[str],
}, total=False)

ModelPsaTicketFactsCategoriesResponseDoc = TypedDict('ModelPsaTicketFactsCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPsaTicketFactsCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPsaTicketFactsCategoriesResponse = TypedDict('ModelPsaTicketFactsCategoriesResponse', {
    'categories': NotRequired[list[ModelPsaTicketFactsCategory]],
}, total=False)

ModelPsaTicketFactsCategory = TypedDict('ModelPsaTicketFactsCategory', {
    'id': NotRequired[int],
    'name': NotRequired[str],
}, total=False)

ModelPsaProbatFactsSubjectsResponseDoc = TypedDict('ModelPsaProbatFactsSubjectsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPsaProBatFactsSubjectsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPsaProBatFactsSubjectsResponse = TypedDict('ModelPsaProBatFactsSubjectsResponse', {
    'category_id': NotRequired[int],
    'category_name': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'subjects': NotRequired[list[ModelPsaProBatFactsSubject]],
}, total=False)

ModelPsaProBatFactsSubject = TypedDict('ModelPsaProBatFactsSubject', {
    'extras': NotRequired[dict[str, Any]],
    'name': NotRequired[str],
    'subject_id': NotRequired[int],
}, total=False)

ModelPsaProbatFactsSubjectResponseDoc = TypedDict('ModelPsaProbatFactsSubjectResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPsaProBatFactsSubjectResult],
    'msg': NotRequired[str],
}, total=False)

ModelPsaProBatFactsSubjectResult = TypedDict('ModelPsaProBatFactsSubjectResult', {
    'bat_profile': NotRequired[str],
    'name': NotRequired[str],
    'player_profile': NotRequired[str],
    'source_url': NotRequired[str],
    'subject_id': NotRequired[str],
}, total=False)

ModelPsaProbatFactsGalleryResponseDoc = TypedDict('ModelPsaProbatFactsGalleryResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPsaProBatFactsGalleryResult],
    'msg': NotRequired[str],
}, total=False)

ModelPsaProBatFactsGalleryResult = TypedDict('ModelPsaProBatFactsGalleryResult', {
    'images': NotRequired[list[ModelPsaProBatFactsGalleryImage]],
    'name': NotRequired[str],
    'source_url': NotRequired[str],
    'subject_id': NotRequired[str],
}, total=False)

ModelPsaProBatFactsGalleryImage = TypedDict('ModelPsaProBatFactsGalleryImage', {
    'caption': NotRequired[str],
    'image_url': NotRequired[str],
}, total=False)

ModelPsaProbatFactsCategoriesResponseDoc = TypedDict('ModelPsaProbatFactsCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPsaProBatFactsCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPsaProBatFactsCategoriesResponse = TypedDict('ModelPsaProBatFactsCategoriesResponse', {
    'categories': NotRequired[list[ModelPsaProBatFactsCategory]],
}, total=False)

ModelPsaProBatFactsCategory = TypedDict('ModelPsaProBatFactsCategory', {
    'id': NotRequired[int],
    'name': NotRequired[str],
}, total=False)

ModelPsaPriceGuideSetsResponseDoc = TypedDict('ModelPsaPriceGuideSetsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPsaPriceGuideSetsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPsaPriceGuideSetsResponse = TypedDict('ModelPsaPriceGuideSetsResponse', {
    'category_path': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'query': NotRequired[str],
    'sets': NotRequired[list[ModelPsaPriceGuideSetSummary]],
    'total_count': NotRequired[int],
    'unavailable_categories': NotRequired[list[str]],
}, total=False)

ModelPsaPriceGuideSetSummary = TypedDict('ModelPsaPriceGuideSetSummary', {
    'category_name': NotRequired[str],
    'category_path': NotRequired[str],
    'set_id': NotRequired[int],
    'set_name': NotRequired[str],
    'set_path': NotRequired[str],
}, total=False)

ModelPsaPriceGuideSetResponseDoc = TypedDict('ModelPsaPriceGuideSetResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPsaPriceGuideSetResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPsaPriceGuideSetResponse = TypedDict('ModelPsaPriceGuideSetResponse', {
    'cards': NotRequired[list[ModelPsaPriceGuideCardPrice]],
    'grades': NotRequired[list[str]],
    'set_id': NotRequired[str],
    'source_url': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelPsaPriceGuideCardPrice = TypedDict('ModelPsaPriceGuideCardPrice', {
    'card_number': NotRequired[str],
    'description': NotRequired[str],
    'item_id': NotRequired[int],
    'prices': NotRequired[dict[str, str]],
}, total=False)

ModelPsaPriceGuideSearchResponseDoc = TypedDict('ModelPsaPriceGuideSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPsaPriceGuideSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPsaPriceGuideSearchResponse = TypedDict('ModelPsaPriceGuideSearchResponse', {
    'extras': NotRequired[dict[str, Any]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'query': NotRequired[str],
    'results': NotRequired[list[ModelPsaPriceGuideSearchResult]],
    'total_count': NotRequired[int],
}, total=False)

ModelPsaPriceGuideSearchResult = TypedDict('ModelPsaPriceGuideSearchResult', {
    'category_name': NotRequired[str],
    'category_path': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'items': NotRequired[list[ModelPsaPriceGuideSearchItem]],
    'set_id': NotRequired[int],
    'set_name': NotRequired[str],
    'set_path': NotRequired[str],
}, total=False)

ModelPsaPriceGuideSearchItem = TypedDict('ModelPsaPriceGuideSearchItem', {
    'extras': NotRequired[dict[str, Any]],
    'item_id': NotRequired[int],
    'name': NotRequired[str],
}, total=False)

ModelPsaPriceGuideCategoriesResponseDoc = TypedDict('ModelPsaPriceGuideCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPsaPriceGuideCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPsaPriceGuideCategoriesResponse = TypedDict('ModelPsaPriceGuideCategoriesResponse', {
    'categories': NotRequired[list[ModelPsaPriceGuideCategory]],
}, total=False)

ModelPsaPriceGuideCategory = TypedDict('ModelPsaPriceGuideCategory', {
    'id': NotRequired[int],
    'name': NotRequired[str],
    'path': NotRequired[str],
}, total=False)

ModelPsaCertLookupResponseDoc = TypedDict('ModelPsaCertLookupResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPsaCertLookupResult],
    'msg': NotRequired[str],
}, total=False)

ModelPsaCertLookupResult = TypedDict('ModelPsaCertLookupResult', {
    'brand_title': NotRequired[str],
    'card_number': NotRequired[str],
    'category': NotRequired[str],
    'cert_number': NotRequired[str],
    'item_grade': NotRequired[str],
    'label_type': NotRequired[str],
    'psa_estimate': NotRequired[str],
    'psa_pop_higher': NotRequired[int],
    'psa_population': NotRequired[int],
    'psa_population_url': NotRequired[str],
    'reverse_cert_barcode': NotRequired[bool],
    'set_registry_note': NotRequired[str],
    'source_url': NotRequired[str],
    'subject': NotRequired[str],
    'title': NotRequired[str],
    'year': NotRequired[str],
}, total=False)

ModelPsaCardFactsSetsResponseDoc = TypedDict('ModelPsaCardFactsSetsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPsaCardFactsSetsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPsaCardFactsSetsResponse = TypedDict('ModelPsaCardFactsSetsResponse', {
    'category_id': NotRequired[int],
    'category_name': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'sets': NotRequired[list[ModelPsaCardFactsSet]],
}, total=False)

ModelPsaCardFactsSet = TypedDict('ModelPsaCardFactsSet', {
    'extras': NotRequired[dict[str, Any]],
    'name': NotRequired[str],
    'set_id': NotRequired[int],
}, total=False)

ModelPsaCardFactsChecklistResponseDoc = TypedDict('ModelPsaCardFactsChecklistResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPsaCardFactsChecklistResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPsaCardFactsChecklistResponse = TypedDict('ModelPsaCardFactsChecklistResponse', {
    'cards': NotRequired[list[ModelPsaCardFactsChecklistCard]],
    'extras': NotRequired[dict[str, Any]],
    'has_checklist': NotRequired[bool],
    'set_id': NotRequired[str],
    'total_cards': NotRequired[int],
}, total=False)

ModelPsaCardFactsChecklistCard = TypedDict('ModelPsaCardFactsChecklistCard', {
    'extras': NotRequired[dict[str, Any]],
    'name': NotRequired[str],
    'number': NotRequired[str],
}, total=False)

ModelPsaCardFactsCategoriesResponseDoc = TypedDict('ModelPsaCardFactsCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPsaCardFactsCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPsaCardFactsCategoriesResponse = TypedDict('ModelPsaCardFactsCategoriesResponse', {
    'categories': NotRequired[list[ModelPsaCardFactsCategory]],
}, total=False)

ModelPsaCardFactsCategory = TypedDict('ModelPsaCardFactsCategory', {
    'id': NotRequired[int],
    'name': NotRequired[str],
}, total=False)

ModelPsaCardFactsCardResponseDoc = TypedDict('ModelPsaCardFactsCardResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPsaCardFactsCardResult],
    'msg': NotRequired[str],
}, total=False)

ModelPsaCardFactsCardResult = TypedDict('ModelPsaCardFactsCardResult', {
    'auction_sales': NotRequired[list[ModelPsaCardFactsAuctionSale]],
    'card_id': NotRequired[str],
    'category_name': NotRequired[str],
    'grades': NotRequired[list[ModelPsaCardFactsGradeStat]],
    'image_url': NotRequired[str],
    'name': NotRequired[str],
    'player_profile': NotRequired[str],
    'set_id': NotRequired[str],
    'set_name': NotRequired[str],
    'source_url': NotRequired[str],
    'spec_number': NotRequired[str],
}, total=False)

ModelPsaCardFactsGradeStat = TypedDict('ModelPsaCardFactsGradeStat', {
    'average_price': NotRequired[str],
    'grade': NotRequired[str],
    'most_recent_price': NotRequired[str],
    'pop_higher': NotRequired[int],
    'population': NotRequired[int],
    'psa_price': NotRequired[str],
}, total=False)

ModelPsaCardFactsAuctionSale = TypedDict('ModelPsaCardFactsAuctionSale', {
    'auction_house': NotRequired[str],
    'auction_seller': NotRequired[str],
    'cert_number': NotRequired[str],
    'date': NotRequired[str],
    'grade': NotRequired[str],
    'lot_number': NotRequired[str],
    'lot_url': NotRequired[str],
    'price': NotRequired[str],
    'sale_type': NotRequired[str],
}, total=False)

ModelPsaAutographFactsSubjectsResponseDoc = TypedDict('ModelPsaAutographFactsSubjectsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPsaAutographFactsSubjectsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPsaAutographFactsSubjectsResponse = TypedDict('ModelPsaAutographFactsSubjectsResponse', {
    'category_id': NotRequired[int],
    'category_name': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'subjects': NotRequired[list[ModelPsaAutographFactsSubject]],
}, total=False)

ModelPsaAutographFactsSubject = TypedDict('ModelPsaAutographFactsSubject', {
    'extras': NotRequired[dict[str, Any]],
    'name': NotRequired[str],
    'subject_id': NotRequired[int],
}, total=False)

ModelPsaAutographFactsSubjectResponseDoc = TypedDict('ModelPsaAutographFactsSubjectResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPsaAutographFactsSubjectResult],
    'msg': NotRequired[str],
}, total=False)

ModelPsaAutographFactsSubjectResult = TypedDict('ModelPsaAutographFactsSubjectResult', {
    'autograph_profile': NotRequired[str],
    'name': NotRequired[str],
    'prices': NotRequired[dict[str, str]],
    'source_url': NotRequired[str],
    'subject_id': NotRequired[str],
    'subject_profile': NotRequired[str],
}, total=False)

ModelPsaAutographFactsGalleryResponseDoc = TypedDict('ModelPsaAutographFactsGalleryResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPsaAutographFactsGalleryResult],
    'msg': NotRequired[str],
}, total=False)

ModelPsaAutographFactsGalleryResult = TypedDict('ModelPsaAutographFactsGalleryResult', {
    'images': NotRequired[list[ModelPsaAutographFactsGalleryImage]],
    'name': NotRequired[str],
    'source_url': NotRequired[str],
    'subject_id': NotRequired[str],
}, total=False)

ModelPsaAutographFactsGalleryImage = TypedDict('ModelPsaAutographFactsGalleryImage', {
    'caption': NotRequired[str],
    'image_url': NotRequired[str],
}, total=False)

ModelPsaAutographFactsCategoriesResponseDoc = TypedDict('ModelPsaAutographFactsCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPsaAutographFactsCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPsaAutographFactsCategoriesResponse = TypedDict('ModelPsaAutographFactsCategoriesResponse', {
    'categories': NotRequired[list[ModelPsaAutographFactsCategory]],
}, total=False)

ModelPsaAutographFactsCategory = TypedDict('ModelPsaAutographFactsCategory', {
    'id': NotRequired[int],
    'name': NotRequired[str],
}, total=False)

PsaAutographfactsCategoriesResponse = ModelPsaAutographFactsCategoriesResponseDoc
PsaAutographfactsCategoriesParams = TypedDict('PsaAutographfactsCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

PsaAutographfactsGalleryResponse = ModelPsaAutographFactsGalleryResponseDoc
PsaAutographfactsGalleryParams = TypedDict('PsaAutographfactsGalleryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'subject_id': Required[str],
}, total=False)

PsaAutographfactsSubjectResponse = ModelPsaAutographFactsSubjectResponseDoc
PsaAutographfactsSubjectParams = TypedDict('PsaAutographfactsSubjectParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'subject_id': Required[str],
}, total=False)

PsaAutographfactsSubjectsResponse = ModelPsaAutographFactsSubjectsResponseDoc
PsaAutographfactsSubjectsParams = TypedDict('PsaAutographfactsSubjectsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'category_id': Required[int],
}, total=False)

PsaCardfactsCardResponse = ModelPsaCardFactsCardResponseDoc
PsaCardfactsCardParams = TypedDict('PsaCardfactsCardParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'card_id': Required[str],
}, total=False)

PsaCardfactsCategoriesResponse = ModelPsaCardFactsCategoriesResponseDoc
PsaCardfactsCategoriesParams = TypedDict('PsaCardfactsCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

PsaCardfactsChecklistResponse = ModelPsaCardFactsChecklistResponseDoc
PsaCardfactsChecklistParams = TypedDict('PsaCardfactsChecklistParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'set_id': Required[str],
}, total=False)

PsaCardfactsPopulationResponse = ModelPsaChartPopulationResponseDoc
PsaCardfactsPopulationParams = TypedDict('PsaCardfactsPopulationParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

PsaCardfactsSetsResponse = ModelPsaCardFactsSetsResponseDoc
PsaCardfactsSetsParams = TypedDict('PsaCardfactsSetsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'category_id': Required[int],
}, total=False)

PsaCertLookupResponse = ModelPsaCertLookupResponseDoc
PsaCertLookupParams = TypedDict('PsaCertLookupParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'cert_number': Required[str],
}, total=False)

PsaPriceGuideCategoriesResponse = ModelPsaPriceGuideCategoriesResponseDoc
PsaPriceGuideCategoriesParams = TypedDict('PsaPriceGuideCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

PsaPriceGuideSearchResponse = ModelPsaPriceGuideSearchResponseDoc
PsaPriceGuideSearchParams = TypedDict('PsaPriceGuideSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

PsaPriceGuideSetResponse = ModelPsaPriceGuideSetResponseDoc
PsaPriceGuideSetParams = TypedDict('PsaPriceGuideSetParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'category_path': Required[str],
    'set_path': Required[str],
    'set_id': Required[str],
}, total=False)

PsaPriceGuideSetsResponse = ModelPsaPriceGuideSetsResponseDoc
PsaPriceGuideSetsParams = TypedDict('PsaPriceGuideSetsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
    'category_path': NotRequired[Literal['baseball-card-values', 'basketball-card-values', 'boxing-card-values', 'football-card-values', 'golf-card-values', 'hockey-card-values', 'soccer-card-values', 'non-sports-tcg-card-values', 'racing-card-values', 'sports-ticket-values', 'tennis-card-values', 'unopened-pack-values', 'presidential-autograph-values', 'sports-autograph-values', 'game-used-bat-values', 'graded-baseball-values']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

PsaProbatfactsCategoriesResponse = ModelPsaProbatFactsCategoriesResponseDoc
PsaProbatfactsCategoriesParams = TypedDict('PsaProbatfactsCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

PsaProbatfactsGalleryResponse = ModelPsaProbatFactsGalleryResponseDoc
PsaProbatfactsGalleryParams = TypedDict('PsaProbatfactsGalleryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'subject_id': Required[str],
}, total=False)

PsaProbatfactsSubjectResponse = ModelPsaProbatFactsSubjectResponseDoc
PsaProbatfactsSubjectParams = TypedDict('PsaProbatfactsSubjectParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'subject_id': Required[str],
}, total=False)

PsaProbatfactsSubjectsResponse = ModelPsaProbatFactsSubjectsResponseDoc
PsaProbatfactsSubjectsParams = TypedDict('PsaProbatfactsSubjectsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'category_id': Required[int],
}, total=False)

PsaTicketfactsCategoriesResponse = ModelPsaTicketFactsCategoriesResponseDoc
PsaTicketfactsCategoriesParams = TypedDict('PsaTicketfactsCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

PsaTicketfactsGalleryResponse = ModelPsaTicketFactsGalleryResponseDoc
PsaTicketfactsGalleryParams = TypedDict('PsaTicketfactsGalleryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'subject_id': Required[str],
}, total=False)

PsaTicketfactsPopulationResponse = ModelPsaChartPopulationResponseDoc
PsaTicketfactsPopulationParams = TypedDict('PsaTicketfactsPopulationParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

PsaTicketfactsPricesResponse = ModelPsaChartTicketPricesResponseDoc
PsaTicketfactsPricesParams = TypedDict('PsaTicketfactsPricesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

PsaTicketfactsSubjectResponse = ModelPsaTicketFactsSubjectResponseDoc
PsaTicketfactsSubjectParams = TypedDict('PsaTicketfactsSubjectParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'subject_id': Required[str],
}, total=False)

PsaTicketfactsSubjectsResponse = ModelPsaTicketFactsSubjectsResponseDoc
PsaTicketfactsSubjectsParams = TypedDict('PsaTicketfactsSubjectsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'category_id': Required[int],
}, total=False)

class PsaGroup:
    @overload
    def autographfacts_categories(self, **params: Unpack[PsaAutographfactsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def autographfacts_categories(self, **params: Unpack[PsaAutographfactsCategoriesTextResponseParams]) -> str: ...
    @overload
    def autographfacts_categories(self, **params: Unpack[PsaAutographfactsCategoriesDefaultParams]) -> PsaAutographfactsCategoriesResponse: ...
    @overload
    def autographfacts_gallery(self, **params: Unpack[PsaAutographfactsGalleryStreamParams]) -> BinaryIO: ...
    @overload
    def autographfacts_gallery(self, **params: Unpack[PsaAutographfactsGalleryTextResponseParams]) -> str: ...
    @overload
    def autographfacts_gallery(self, **params: Unpack[PsaAutographfactsGalleryDefaultParams]) -> PsaAutographfactsGalleryResponse: ...
    @overload
    def autographfacts_subject(self, **params: Unpack[PsaAutographfactsSubjectStreamParams]) -> BinaryIO: ...
    @overload
    def autographfacts_subject(self, **params: Unpack[PsaAutographfactsSubjectTextResponseParams]) -> str: ...
    @overload
    def autographfacts_subject(self, **params: Unpack[PsaAutographfactsSubjectDefaultParams]) -> PsaAutographfactsSubjectResponse: ...
    @overload
    def autographfacts_subjects(self, **params: Unpack[PsaAutographfactsSubjectsStreamParams]) -> BinaryIO: ...
    @overload
    def autographfacts_subjects(self, **params: Unpack[PsaAutographfactsSubjectsTextResponseParams]) -> str: ...
    @overload
    def autographfacts_subjects(self, **params: Unpack[PsaAutographfactsSubjectsDefaultParams]) -> PsaAutographfactsSubjectsResponse: ...
    @overload
    def cardfacts_card(self, **params: Unpack[PsaCardfactsCardStreamParams]) -> BinaryIO: ...
    @overload
    def cardfacts_card(self, **params: Unpack[PsaCardfactsCardTextResponseParams]) -> str: ...
    @overload
    def cardfacts_card(self, **params: Unpack[PsaCardfactsCardDefaultParams]) -> PsaCardfactsCardResponse: ...
    @overload
    def cardfacts_categories(self, **params: Unpack[PsaCardfactsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def cardfacts_categories(self, **params: Unpack[PsaCardfactsCategoriesTextResponseParams]) -> str: ...
    @overload
    def cardfacts_categories(self, **params: Unpack[PsaCardfactsCategoriesDefaultParams]) -> PsaCardfactsCategoriesResponse: ...
    @overload
    def cardfacts_checklist(self, **params: Unpack[PsaCardfactsChecklistStreamParams]) -> BinaryIO: ...
    @overload
    def cardfacts_checklist(self, **params: Unpack[PsaCardfactsChecklistTextResponseParams]) -> str: ...
    @overload
    def cardfacts_checklist(self, **params: Unpack[PsaCardfactsChecklistDefaultParams]) -> PsaCardfactsChecklistResponse: ...
    @overload
    def cardfacts_population(self, **params: Unpack[PsaCardfactsPopulationStreamParams]) -> BinaryIO: ...
    @overload
    def cardfacts_population(self, **params: Unpack[PsaCardfactsPopulationTextResponseParams]) -> str: ...
    @overload
    def cardfacts_population(self, **params: Unpack[PsaCardfactsPopulationDefaultParams]) -> PsaCardfactsPopulationResponse: ...
    @overload
    def cardfacts_sets(self, **params: Unpack[PsaCardfactsSetsStreamParams]) -> BinaryIO: ...
    @overload
    def cardfacts_sets(self, **params: Unpack[PsaCardfactsSetsTextResponseParams]) -> str: ...
    @overload
    def cardfacts_sets(self, **params: Unpack[PsaCardfactsSetsDefaultParams]) -> PsaCardfactsSetsResponse: ...
    @overload
    def cert_lookup(self, **params: Unpack[PsaCertLookupStreamParams]) -> BinaryIO: ...
    @overload
    def cert_lookup(self, **params: Unpack[PsaCertLookupTextResponseParams]) -> str: ...
    @overload
    def cert_lookup(self, **params: Unpack[PsaCertLookupDefaultParams]) -> PsaCertLookupResponse: ...
    @overload
    def price_guide_categories(self, **params: Unpack[PsaPriceGuideCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def price_guide_categories(self, **params: Unpack[PsaPriceGuideCategoriesTextResponseParams]) -> str: ...
    @overload
    def price_guide_categories(self, **params: Unpack[PsaPriceGuideCategoriesDefaultParams]) -> PsaPriceGuideCategoriesResponse: ...
    @overload
    def price_guide_search(self, **params: Unpack[PsaPriceGuideSearchStreamParams]) -> BinaryIO: ...
    @overload
    def price_guide_search(self, **params: Unpack[PsaPriceGuideSearchTextResponseParams]) -> str: ...
    @overload
    def price_guide_search(self, **params: Unpack[PsaPriceGuideSearchDefaultParams]) -> PsaPriceGuideSearchResponse: ...
    @overload
    def price_guide_set(self, **params: Unpack[PsaPriceGuideSetStreamParams]) -> BinaryIO: ...
    @overload
    def price_guide_set(self, **params: Unpack[PsaPriceGuideSetTextResponseParams]) -> str: ...
    @overload
    def price_guide_set(self, **params: Unpack[PsaPriceGuideSetDefaultParams]) -> PsaPriceGuideSetResponse: ...
    @overload
    def price_guide_sets(self, **params: Unpack[PsaPriceGuideSetsStreamParams]) -> BinaryIO: ...
    @overload
    def price_guide_sets(self, **params: Unpack[PsaPriceGuideSetsTextResponseParams]) -> str: ...
    @overload
    def price_guide_sets(self, **params: Unpack[PsaPriceGuideSetsDefaultParams]) -> PsaPriceGuideSetsResponse: ...
    @overload
    def probatfacts_categories(self, **params: Unpack[PsaProbatfactsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def probatfacts_categories(self, **params: Unpack[PsaProbatfactsCategoriesTextResponseParams]) -> str: ...
    @overload
    def probatfacts_categories(self, **params: Unpack[PsaProbatfactsCategoriesDefaultParams]) -> PsaProbatfactsCategoriesResponse: ...
    @overload
    def probatfacts_gallery(self, **params: Unpack[PsaProbatfactsGalleryStreamParams]) -> BinaryIO: ...
    @overload
    def probatfacts_gallery(self, **params: Unpack[PsaProbatfactsGalleryTextResponseParams]) -> str: ...
    @overload
    def probatfacts_gallery(self, **params: Unpack[PsaProbatfactsGalleryDefaultParams]) -> PsaProbatfactsGalleryResponse: ...
    @overload
    def probatfacts_subject(self, **params: Unpack[PsaProbatfactsSubjectStreamParams]) -> BinaryIO: ...
    @overload
    def probatfacts_subject(self, **params: Unpack[PsaProbatfactsSubjectTextResponseParams]) -> str: ...
    @overload
    def probatfacts_subject(self, **params: Unpack[PsaProbatfactsSubjectDefaultParams]) -> PsaProbatfactsSubjectResponse: ...
    @overload
    def probatfacts_subjects(self, **params: Unpack[PsaProbatfactsSubjectsStreamParams]) -> BinaryIO: ...
    @overload
    def probatfacts_subjects(self, **params: Unpack[PsaProbatfactsSubjectsTextResponseParams]) -> str: ...
    @overload
    def probatfacts_subjects(self, **params: Unpack[PsaProbatfactsSubjectsDefaultParams]) -> PsaProbatfactsSubjectsResponse: ...
    @overload
    def ticketfacts_categories(self, **params: Unpack[PsaTicketfactsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def ticketfacts_categories(self, **params: Unpack[PsaTicketfactsCategoriesTextResponseParams]) -> str: ...
    @overload
    def ticketfacts_categories(self, **params: Unpack[PsaTicketfactsCategoriesDefaultParams]) -> PsaTicketfactsCategoriesResponse: ...
    @overload
    def ticketfacts_gallery(self, **params: Unpack[PsaTicketfactsGalleryStreamParams]) -> BinaryIO: ...
    @overload
    def ticketfacts_gallery(self, **params: Unpack[PsaTicketfactsGalleryTextResponseParams]) -> str: ...
    @overload
    def ticketfacts_gallery(self, **params: Unpack[PsaTicketfactsGalleryDefaultParams]) -> PsaTicketfactsGalleryResponse: ...
    @overload
    def ticketfacts_population(self, **params: Unpack[PsaTicketfactsPopulationStreamParams]) -> BinaryIO: ...
    @overload
    def ticketfacts_population(self, **params: Unpack[PsaTicketfactsPopulationTextResponseParams]) -> str: ...
    @overload
    def ticketfacts_population(self, **params: Unpack[PsaTicketfactsPopulationDefaultParams]) -> PsaTicketfactsPopulationResponse: ...
    @overload
    def ticketfacts_prices(self, **params: Unpack[PsaTicketfactsPricesStreamParams]) -> BinaryIO: ...
    @overload
    def ticketfacts_prices(self, **params: Unpack[PsaTicketfactsPricesTextResponseParams]) -> str: ...
    @overload
    def ticketfacts_prices(self, **params: Unpack[PsaTicketfactsPricesDefaultParams]) -> PsaTicketfactsPricesResponse: ...
    @overload
    def ticketfacts_subject(self, **params: Unpack[PsaTicketfactsSubjectStreamParams]) -> BinaryIO: ...
    @overload
    def ticketfacts_subject(self, **params: Unpack[PsaTicketfactsSubjectTextResponseParams]) -> str: ...
    @overload
    def ticketfacts_subject(self, **params: Unpack[PsaTicketfactsSubjectDefaultParams]) -> PsaTicketfactsSubjectResponse: ...
    @overload
    def ticketfacts_subjects(self, **params: Unpack[PsaTicketfactsSubjectsStreamParams]) -> BinaryIO: ...
    @overload
    def ticketfacts_subjects(self, **params: Unpack[PsaTicketfactsSubjectsTextResponseParams]) -> str: ...
    @overload
    def ticketfacts_subjects(self, **params: Unpack[PsaTicketfactsSubjectsDefaultParams]) -> PsaTicketfactsSubjectsResponse: ...

OperationId = Literal[
    'psa-autographfacts-categories',
    'psa-autographfacts-gallery',
    'psa-autographfacts-subject',
    'psa-autographfacts-subjects',
    'psa-cardfacts-card',
    'psa-cardfacts-categories',
    'psa-cardfacts-checklist',
    'psa-cardfacts-population',
    'psa-cardfacts-sets',
    'psa-cert-lookup',
    'psa-price-guide-categories',
    'psa-price-guide-search',
    'psa-price-guide-set',
    'psa-price-guide-sets',
    'psa-probatfacts-categories',
    'psa-probatfacts-gallery',
    'psa-probatfacts-subject',
    'psa-probatfacts-subjects',
    'psa-ticketfacts-categories',
    'psa-ticketfacts-gallery',
    'psa-ticketfacts-population',
    'psa-ticketfacts-prices',
    'psa-ticketfacts-subject',
    'psa-ticketfacts-subjects',
]

class CrawloraClient:
    psa: PsaGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['psa-autographfacts-categories'],
        params: PsaAutographfactsCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaAutographfactsCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['psa-autographfacts-gallery'],
        params: PsaAutographfactsGalleryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaAutographfactsGalleryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['psa-autographfacts-subject'],
        params: PsaAutographfactsSubjectParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaAutographfactsSubjectResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['psa-autographfacts-subjects'],
        params: PsaAutographfactsSubjectsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaAutographfactsSubjectsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['psa-cardfacts-card'],
        params: PsaCardfactsCardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaCardfactsCardResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['psa-cardfacts-categories'],
        params: PsaCardfactsCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaCardfactsCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['psa-cardfacts-checklist'],
        params: PsaCardfactsChecklistParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaCardfactsChecklistResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['psa-cardfacts-population'],
        params: PsaCardfactsPopulationParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaCardfactsPopulationResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['psa-cardfacts-sets'],
        params: PsaCardfactsSetsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaCardfactsSetsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['psa-cert-lookup'],
        params: PsaCertLookupParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaCertLookupResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['psa-price-guide-categories'],
        params: PsaPriceGuideCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaPriceGuideCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['psa-price-guide-search'],
        params: PsaPriceGuideSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaPriceGuideSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['psa-price-guide-set'],
        params: PsaPriceGuideSetParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaPriceGuideSetResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['psa-price-guide-sets'],
        params: PsaPriceGuideSetsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaPriceGuideSetsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['psa-probatfacts-categories'],
        params: PsaProbatfactsCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaProbatfactsCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['psa-probatfacts-gallery'],
        params: PsaProbatfactsGalleryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaProbatfactsGalleryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['psa-probatfacts-subject'],
        params: PsaProbatfactsSubjectParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaProbatfactsSubjectResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['psa-probatfacts-subjects'],
        params: PsaProbatfactsSubjectsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaProbatfactsSubjectsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['psa-ticketfacts-categories'],
        params: PsaTicketfactsCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaTicketfactsCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['psa-ticketfacts-gallery'],
        params: PsaTicketfactsGalleryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaTicketfactsGalleryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['psa-ticketfacts-population'],
        params: PsaTicketfactsPopulationParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaTicketfactsPopulationResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['psa-ticketfacts-prices'],
        params: PsaTicketfactsPricesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaTicketfactsPricesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['psa-ticketfacts-subject'],
        params: PsaTicketfactsSubjectParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaTicketfactsSubjectResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['psa-ticketfacts-subjects'],
        params: PsaTicketfactsSubjectsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaTicketfactsSubjectsResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['psa-autographfacts-categories'],
        params: PsaAutographfactsCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaAutographfactsCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['psa-autographfacts-gallery'],
        params: PsaAutographfactsGalleryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaAutographfactsGalleryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['psa-autographfacts-subject'],
        params: PsaAutographfactsSubjectParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaAutographfactsSubjectResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['psa-autographfacts-subjects'],
        params: PsaAutographfactsSubjectsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaAutographfactsSubjectsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['psa-cardfacts-card'],
        params: PsaCardfactsCardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaCardfactsCardResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['psa-cardfacts-categories'],
        params: PsaCardfactsCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaCardfactsCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['psa-cardfacts-checklist'],
        params: PsaCardfactsChecklistParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaCardfactsChecklistResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['psa-cardfacts-population'],
        params: PsaCardfactsPopulationParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaCardfactsPopulationResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['psa-cardfacts-sets'],
        params: PsaCardfactsSetsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaCardfactsSetsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['psa-cert-lookup'],
        params: PsaCertLookupParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaCertLookupResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['psa-price-guide-categories'],
        params: PsaPriceGuideCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaPriceGuideCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['psa-price-guide-search'],
        params: PsaPriceGuideSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaPriceGuideSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['psa-price-guide-set'],
        params: PsaPriceGuideSetParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaPriceGuideSetResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['psa-price-guide-sets'],
        params: PsaPriceGuideSetsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaPriceGuideSetsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['psa-probatfacts-categories'],
        params: PsaProbatfactsCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaProbatfactsCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['psa-probatfacts-gallery'],
        params: PsaProbatfactsGalleryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaProbatfactsGalleryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['psa-probatfacts-subject'],
        params: PsaProbatfactsSubjectParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaProbatfactsSubjectResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['psa-probatfacts-subjects'],
        params: PsaProbatfactsSubjectsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaProbatfactsSubjectsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['psa-ticketfacts-categories'],
        params: PsaTicketfactsCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaTicketfactsCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['psa-ticketfacts-gallery'],
        params: PsaTicketfactsGalleryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaTicketfactsGalleryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['psa-ticketfacts-population'],
        params: PsaTicketfactsPopulationParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaTicketfactsPopulationResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['psa-ticketfacts-prices'],
        params: PsaTicketfactsPricesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaTicketfactsPricesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['psa-ticketfacts-subject'],
        params: PsaTicketfactsSubjectParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaTicketfactsSubjectResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['psa-ticketfacts-subjects'],
        params: PsaTicketfactsSubjectsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PsaTicketfactsSubjectsResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class PSAClient(CrawloraClient):
    def __enter__(self) -> PSAClient: ...
    @overload
    def autographfacts_categories(self, **params: Unpack[PsaAutographfactsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def autographfacts_categories(self, **params: Unpack[PsaAutographfactsCategoriesTextResponseParams]) -> str: ...
    @overload
    def autographfacts_categories(self, **params: Unpack[PsaAutographfactsCategoriesDefaultParams]) -> PsaAutographfactsCategoriesResponse: ...
    @overload
    def autographfacts_gallery(self, **params: Unpack[PsaAutographfactsGalleryStreamParams]) -> BinaryIO: ...
    @overload
    def autographfacts_gallery(self, **params: Unpack[PsaAutographfactsGalleryTextResponseParams]) -> str: ...
    @overload
    def autographfacts_gallery(self, **params: Unpack[PsaAutographfactsGalleryDefaultParams]) -> PsaAutographfactsGalleryResponse: ...
    @overload
    def autographfacts_subject(self, **params: Unpack[PsaAutographfactsSubjectStreamParams]) -> BinaryIO: ...
    @overload
    def autographfacts_subject(self, **params: Unpack[PsaAutographfactsSubjectTextResponseParams]) -> str: ...
    @overload
    def autographfacts_subject(self, **params: Unpack[PsaAutographfactsSubjectDefaultParams]) -> PsaAutographfactsSubjectResponse: ...
    @overload
    def autographfacts_subjects(self, **params: Unpack[PsaAutographfactsSubjectsStreamParams]) -> BinaryIO: ...
    @overload
    def autographfacts_subjects(self, **params: Unpack[PsaAutographfactsSubjectsTextResponseParams]) -> str: ...
    @overload
    def autographfacts_subjects(self, **params: Unpack[PsaAutographfactsSubjectsDefaultParams]) -> PsaAutographfactsSubjectsResponse: ...
    @overload
    def cardfacts_card(self, **params: Unpack[PsaCardfactsCardStreamParams]) -> BinaryIO: ...
    @overload
    def cardfacts_card(self, **params: Unpack[PsaCardfactsCardTextResponseParams]) -> str: ...
    @overload
    def cardfacts_card(self, **params: Unpack[PsaCardfactsCardDefaultParams]) -> PsaCardfactsCardResponse: ...
    @overload
    def cardfacts_categories(self, **params: Unpack[PsaCardfactsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def cardfacts_categories(self, **params: Unpack[PsaCardfactsCategoriesTextResponseParams]) -> str: ...
    @overload
    def cardfacts_categories(self, **params: Unpack[PsaCardfactsCategoriesDefaultParams]) -> PsaCardfactsCategoriesResponse: ...
    @overload
    def cardfacts_checklist(self, **params: Unpack[PsaCardfactsChecklistStreamParams]) -> BinaryIO: ...
    @overload
    def cardfacts_checklist(self, **params: Unpack[PsaCardfactsChecklistTextResponseParams]) -> str: ...
    @overload
    def cardfacts_checklist(self, **params: Unpack[PsaCardfactsChecklistDefaultParams]) -> PsaCardfactsChecklistResponse: ...
    @overload
    def cardfacts_population(self, **params: Unpack[PsaCardfactsPopulationStreamParams]) -> BinaryIO: ...
    @overload
    def cardfacts_population(self, **params: Unpack[PsaCardfactsPopulationTextResponseParams]) -> str: ...
    @overload
    def cardfacts_population(self, **params: Unpack[PsaCardfactsPopulationDefaultParams]) -> PsaCardfactsPopulationResponse: ...
    @overload
    def cardfacts_sets(self, **params: Unpack[PsaCardfactsSetsStreamParams]) -> BinaryIO: ...
    @overload
    def cardfacts_sets(self, **params: Unpack[PsaCardfactsSetsTextResponseParams]) -> str: ...
    @overload
    def cardfacts_sets(self, **params: Unpack[PsaCardfactsSetsDefaultParams]) -> PsaCardfactsSetsResponse: ...
    @overload
    def cert_lookup(self, **params: Unpack[PsaCertLookupStreamParams]) -> BinaryIO: ...
    @overload
    def cert_lookup(self, **params: Unpack[PsaCertLookupTextResponseParams]) -> str: ...
    @overload
    def cert_lookup(self, **params: Unpack[PsaCertLookupDefaultParams]) -> PsaCertLookupResponse: ...
    @overload
    def price_guide_categories(self, **params: Unpack[PsaPriceGuideCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def price_guide_categories(self, **params: Unpack[PsaPriceGuideCategoriesTextResponseParams]) -> str: ...
    @overload
    def price_guide_categories(self, **params: Unpack[PsaPriceGuideCategoriesDefaultParams]) -> PsaPriceGuideCategoriesResponse: ...
    @overload
    def price_guide_search(self, **params: Unpack[PsaPriceGuideSearchStreamParams]) -> BinaryIO: ...
    @overload
    def price_guide_search(self, **params: Unpack[PsaPriceGuideSearchTextResponseParams]) -> str: ...
    @overload
    def price_guide_search(self, **params: Unpack[PsaPriceGuideSearchDefaultParams]) -> PsaPriceGuideSearchResponse: ...
    @overload
    def price_guide_set(self, **params: Unpack[PsaPriceGuideSetStreamParams]) -> BinaryIO: ...
    @overload
    def price_guide_set(self, **params: Unpack[PsaPriceGuideSetTextResponseParams]) -> str: ...
    @overload
    def price_guide_set(self, **params: Unpack[PsaPriceGuideSetDefaultParams]) -> PsaPriceGuideSetResponse: ...
    @overload
    def price_guide_sets(self, **params: Unpack[PsaPriceGuideSetsStreamParams]) -> BinaryIO: ...
    @overload
    def price_guide_sets(self, **params: Unpack[PsaPriceGuideSetsTextResponseParams]) -> str: ...
    @overload
    def price_guide_sets(self, **params: Unpack[PsaPriceGuideSetsDefaultParams]) -> PsaPriceGuideSetsResponse: ...
    @overload
    def probatfacts_categories(self, **params: Unpack[PsaProbatfactsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def probatfacts_categories(self, **params: Unpack[PsaProbatfactsCategoriesTextResponseParams]) -> str: ...
    @overload
    def probatfacts_categories(self, **params: Unpack[PsaProbatfactsCategoriesDefaultParams]) -> PsaProbatfactsCategoriesResponse: ...
    @overload
    def probatfacts_gallery(self, **params: Unpack[PsaProbatfactsGalleryStreamParams]) -> BinaryIO: ...
    @overload
    def probatfacts_gallery(self, **params: Unpack[PsaProbatfactsGalleryTextResponseParams]) -> str: ...
    @overload
    def probatfacts_gallery(self, **params: Unpack[PsaProbatfactsGalleryDefaultParams]) -> PsaProbatfactsGalleryResponse: ...
    @overload
    def probatfacts_subject(self, **params: Unpack[PsaProbatfactsSubjectStreamParams]) -> BinaryIO: ...
    @overload
    def probatfacts_subject(self, **params: Unpack[PsaProbatfactsSubjectTextResponseParams]) -> str: ...
    @overload
    def probatfacts_subject(self, **params: Unpack[PsaProbatfactsSubjectDefaultParams]) -> PsaProbatfactsSubjectResponse: ...
    @overload
    def probatfacts_subjects(self, **params: Unpack[PsaProbatfactsSubjectsStreamParams]) -> BinaryIO: ...
    @overload
    def probatfacts_subjects(self, **params: Unpack[PsaProbatfactsSubjectsTextResponseParams]) -> str: ...
    @overload
    def probatfacts_subjects(self, **params: Unpack[PsaProbatfactsSubjectsDefaultParams]) -> PsaProbatfactsSubjectsResponse: ...
    @overload
    def ticketfacts_categories(self, **params: Unpack[PsaTicketfactsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def ticketfacts_categories(self, **params: Unpack[PsaTicketfactsCategoriesTextResponseParams]) -> str: ...
    @overload
    def ticketfacts_categories(self, **params: Unpack[PsaTicketfactsCategoriesDefaultParams]) -> PsaTicketfactsCategoriesResponse: ...
    @overload
    def ticketfacts_gallery(self, **params: Unpack[PsaTicketfactsGalleryStreamParams]) -> BinaryIO: ...
    @overload
    def ticketfacts_gallery(self, **params: Unpack[PsaTicketfactsGalleryTextResponseParams]) -> str: ...
    @overload
    def ticketfacts_gallery(self, **params: Unpack[PsaTicketfactsGalleryDefaultParams]) -> PsaTicketfactsGalleryResponse: ...
    @overload
    def ticketfacts_population(self, **params: Unpack[PsaTicketfactsPopulationStreamParams]) -> BinaryIO: ...
    @overload
    def ticketfacts_population(self, **params: Unpack[PsaTicketfactsPopulationTextResponseParams]) -> str: ...
    @overload
    def ticketfacts_population(self, **params: Unpack[PsaTicketfactsPopulationDefaultParams]) -> PsaTicketfactsPopulationResponse: ...
    @overload
    def ticketfacts_prices(self, **params: Unpack[PsaTicketfactsPricesStreamParams]) -> BinaryIO: ...
    @overload
    def ticketfacts_prices(self, **params: Unpack[PsaTicketfactsPricesTextResponseParams]) -> str: ...
    @overload
    def ticketfacts_prices(self, **params: Unpack[PsaTicketfactsPricesDefaultParams]) -> PsaTicketfactsPricesResponse: ...
    @overload
    def ticketfacts_subject(self, **params: Unpack[PsaTicketfactsSubjectStreamParams]) -> BinaryIO: ...
    @overload
    def ticketfacts_subject(self, **params: Unpack[PsaTicketfactsSubjectTextResponseParams]) -> str: ...
    @overload
    def ticketfacts_subject(self, **params: Unpack[PsaTicketfactsSubjectDefaultParams]) -> PsaTicketfactsSubjectResponse: ...
    @overload
    def ticketfacts_subjects(self, **params: Unpack[PsaTicketfactsSubjectsStreamParams]) -> BinaryIO: ...
    @overload
    def ticketfacts_subjects(self, **params: Unpack[PsaTicketfactsSubjectsTextResponseParams]) -> str: ...
    @overload
    def ticketfacts_subjects(self, **params: Unpack[PsaTicketfactsSubjectsDefaultParams]) -> PsaTicketfactsSubjectsResponse: ...

class AsyncPSAClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncPSAClient: ...
    psa: _AsyncPsaGroup
    @overload
    async def autographfacts_categories(self, **params: Unpack[PsaAutographfactsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def autographfacts_categories(self, **params: Unpack[PsaAutographfactsCategoriesTextResponseParams]) -> str: ...
    @overload
    async def autographfacts_categories(self, **params: Unpack[PsaAutographfactsCategoriesDefaultParams]) -> PsaAutographfactsCategoriesResponse: ...
    @overload
    async def autographfacts_gallery(self, **params: Unpack[PsaAutographfactsGalleryStreamParams]) -> BinaryIO: ...
    @overload
    async def autographfacts_gallery(self, **params: Unpack[PsaAutographfactsGalleryTextResponseParams]) -> str: ...
    @overload
    async def autographfacts_gallery(self, **params: Unpack[PsaAutographfactsGalleryDefaultParams]) -> PsaAutographfactsGalleryResponse: ...
    @overload
    async def autographfacts_subject(self, **params: Unpack[PsaAutographfactsSubjectStreamParams]) -> BinaryIO: ...
    @overload
    async def autographfacts_subject(self, **params: Unpack[PsaAutographfactsSubjectTextResponseParams]) -> str: ...
    @overload
    async def autographfacts_subject(self, **params: Unpack[PsaAutographfactsSubjectDefaultParams]) -> PsaAutographfactsSubjectResponse: ...
    @overload
    async def autographfacts_subjects(self, **params: Unpack[PsaAutographfactsSubjectsStreamParams]) -> BinaryIO: ...
    @overload
    async def autographfacts_subjects(self, **params: Unpack[PsaAutographfactsSubjectsTextResponseParams]) -> str: ...
    @overload
    async def autographfacts_subjects(self, **params: Unpack[PsaAutographfactsSubjectsDefaultParams]) -> PsaAutographfactsSubjectsResponse: ...
    @overload
    async def cardfacts_card(self, **params: Unpack[PsaCardfactsCardStreamParams]) -> BinaryIO: ...
    @overload
    async def cardfacts_card(self, **params: Unpack[PsaCardfactsCardTextResponseParams]) -> str: ...
    @overload
    async def cardfacts_card(self, **params: Unpack[PsaCardfactsCardDefaultParams]) -> PsaCardfactsCardResponse: ...
    @overload
    async def cardfacts_categories(self, **params: Unpack[PsaCardfactsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def cardfacts_categories(self, **params: Unpack[PsaCardfactsCategoriesTextResponseParams]) -> str: ...
    @overload
    async def cardfacts_categories(self, **params: Unpack[PsaCardfactsCategoriesDefaultParams]) -> PsaCardfactsCategoriesResponse: ...
    @overload
    async def cardfacts_checklist(self, **params: Unpack[PsaCardfactsChecklistStreamParams]) -> BinaryIO: ...
    @overload
    async def cardfacts_checklist(self, **params: Unpack[PsaCardfactsChecklistTextResponseParams]) -> str: ...
    @overload
    async def cardfacts_checklist(self, **params: Unpack[PsaCardfactsChecklistDefaultParams]) -> PsaCardfactsChecklistResponse: ...
    @overload
    async def cardfacts_population(self, **params: Unpack[PsaCardfactsPopulationStreamParams]) -> BinaryIO: ...
    @overload
    async def cardfacts_population(self, **params: Unpack[PsaCardfactsPopulationTextResponseParams]) -> str: ...
    @overload
    async def cardfacts_population(self, **params: Unpack[PsaCardfactsPopulationDefaultParams]) -> PsaCardfactsPopulationResponse: ...
    @overload
    async def cardfacts_sets(self, **params: Unpack[PsaCardfactsSetsStreamParams]) -> BinaryIO: ...
    @overload
    async def cardfacts_sets(self, **params: Unpack[PsaCardfactsSetsTextResponseParams]) -> str: ...
    @overload
    async def cardfacts_sets(self, **params: Unpack[PsaCardfactsSetsDefaultParams]) -> PsaCardfactsSetsResponse: ...
    @overload
    async def cert_lookup(self, **params: Unpack[PsaCertLookupStreamParams]) -> BinaryIO: ...
    @overload
    async def cert_lookup(self, **params: Unpack[PsaCertLookupTextResponseParams]) -> str: ...
    @overload
    async def cert_lookup(self, **params: Unpack[PsaCertLookupDefaultParams]) -> PsaCertLookupResponse: ...
    @overload
    async def price_guide_categories(self, **params: Unpack[PsaPriceGuideCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def price_guide_categories(self, **params: Unpack[PsaPriceGuideCategoriesTextResponseParams]) -> str: ...
    @overload
    async def price_guide_categories(self, **params: Unpack[PsaPriceGuideCategoriesDefaultParams]) -> PsaPriceGuideCategoriesResponse: ...
    @overload
    async def price_guide_search(self, **params: Unpack[PsaPriceGuideSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def price_guide_search(self, **params: Unpack[PsaPriceGuideSearchTextResponseParams]) -> str: ...
    @overload
    async def price_guide_search(self, **params: Unpack[PsaPriceGuideSearchDefaultParams]) -> PsaPriceGuideSearchResponse: ...
    @overload
    async def price_guide_set(self, **params: Unpack[PsaPriceGuideSetStreamParams]) -> BinaryIO: ...
    @overload
    async def price_guide_set(self, **params: Unpack[PsaPriceGuideSetTextResponseParams]) -> str: ...
    @overload
    async def price_guide_set(self, **params: Unpack[PsaPriceGuideSetDefaultParams]) -> PsaPriceGuideSetResponse: ...
    @overload
    async def price_guide_sets(self, **params: Unpack[PsaPriceGuideSetsStreamParams]) -> BinaryIO: ...
    @overload
    async def price_guide_sets(self, **params: Unpack[PsaPriceGuideSetsTextResponseParams]) -> str: ...
    @overload
    async def price_guide_sets(self, **params: Unpack[PsaPriceGuideSetsDefaultParams]) -> PsaPriceGuideSetsResponse: ...
    @overload
    async def probatfacts_categories(self, **params: Unpack[PsaProbatfactsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def probatfacts_categories(self, **params: Unpack[PsaProbatfactsCategoriesTextResponseParams]) -> str: ...
    @overload
    async def probatfacts_categories(self, **params: Unpack[PsaProbatfactsCategoriesDefaultParams]) -> PsaProbatfactsCategoriesResponse: ...
    @overload
    async def probatfacts_gallery(self, **params: Unpack[PsaProbatfactsGalleryStreamParams]) -> BinaryIO: ...
    @overload
    async def probatfacts_gallery(self, **params: Unpack[PsaProbatfactsGalleryTextResponseParams]) -> str: ...
    @overload
    async def probatfacts_gallery(self, **params: Unpack[PsaProbatfactsGalleryDefaultParams]) -> PsaProbatfactsGalleryResponse: ...
    @overload
    async def probatfacts_subject(self, **params: Unpack[PsaProbatfactsSubjectStreamParams]) -> BinaryIO: ...
    @overload
    async def probatfacts_subject(self, **params: Unpack[PsaProbatfactsSubjectTextResponseParams]) -> str: ...
    @overload
    async def probatfacts_subject(self, **params: Unpack[PsaProbatfactsSubjectDefaultParams]) -> PsaProbatfactsSubjectResponse: ...
    @overload
    async def probatfacts_subjects(self, **params: Unpack[PsaProbatfactsSubjectsStreamParams]) -> BinaryIO: ...
    @overload
    async def probatfacts_subjects(self, **params: Unpack[PsaProbatfactsSubjectsTextResponseParams]) -> str: ...
    @overload
    async def probatfacts_subjects(self, **params: Unpack[PsaProbatfactsSubjectsDefaultParams]) -> PsaProbatfactsSubjectsResponse: ...
    @overload
    async def ticketfacts_categories(self, **params: Unpack[PsaTicketfactsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def ticketfacts_categories(self, **params: Unpack[PsaTicketfactsCategoriesTextResponseParams]) -> str: ...
    @overload
    async def ticketfacts_categories(self, **params: Unpack[PsaTicketfactsCategoriesDefaultParams]) -> PsaTicketfactsCategoriesResponse: ...
    @overload
    async def ticketfacts_gallery(self, **params: Unpack[PsaTicketfactsGalleryStreamParams]) -> BinaryIO: ...
    @overload
    async def ticketfacts_gallery(self, **params: Unpack[PsaTicketfactsGalleryTextResponseParams]) -> str: ...
    @overload
    async def ticketfacts_gallery(self, **params: Unpack[PsaTicketfactsGalleryDefaultParams]) -> PsaTicketfactsGalleryResponse: ...
    @overload
    async def ticketfacts_population(self, **params: Unpack[PsaTicketfactsPopulationStreamParams]) -> BinaryIO: ...
    @overload
    async def ticketfacts_population(self, **params: Unpack[PsaTicketfactsPopulationTextResponseParams]) -> str: ...
    @overload
    async def ticketfacts_population(self, **params: Unpack[PsaTicketfactsPopulationDefaultParams]) -> PsaTicketfactsPopulationResponse: ...
    @overload
    async def ticketfacts_prices(self, **params: Unpack[PsaTicketfactsPricesStreamParams]) -> BinaryIO: ...
    @overload
    async def ticketfacts_prices(self, **params: Unpack[PsaTicketfactsPricesTextResponseParams]) -> str: ...
    @overload
    async def ticketfacts_prices(self, **params: Unpack[PsaTicketfactsPricesDefaultParams]) -> PsaTicketfactsPricesResponse: ...
    @overload
    async def ticketfacts_subject(self, **params: Unpack[PsaTicketfactsSubjectStreamParams]) -> BinaryIO: ...
    @overload
    async def ticketfacts_subject(self, **params: Unpack[PsaTicketfactsSubjectTextResponseParams]) -> str: ...
    @overload
    async def ticketfacts_subject(self, **params: Unpack[PsaTicketfactsSubjectDefaultParams]) -> PsaTicketfactsSubjectResponse: ...
    @overload
    async def ticketfacts_subjects(self, **params: Unpack[PsaTicketfactsSubjectsStreamParams]) -> BinaryIO: ...
    @overload
    async def ticketfacts_subjects(self, **params: Unpack[PsaTicketfactsSubjectsTextResponseParams]) -> str: ...
    @overload
    async def ticketfacts_subjects(self, **params: Unpack[PsaTicketfactsSubjectsDefaultParams]) -> PsaTicketfactsSubjectsResponse: ...

class _AsyncPsaGroup:
    @overload
    async def autographfacts_categories(self, **params: Unpack[PsaAutographfactsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def autographfacts_categories(self, **params: Unpack[PsaAutographfactsCategoriesTextResponseParams]) -> str: ...
    @overload
    async def autographfacts_categories(self, **params: Unpack[PsaAutographfactsCategoriesDefaultParams]) -> PsaAutographfactsCategoriesResponse: ...
    @overload
    async def autographfacts_gallery(self, **params: Unpack[PsaAutographfactsGalleryStreamParams]) -> BinaryIO: ...
    @overload
    async def autographfacts_gallery(self, **params: Unpack[PsaAutographfactsGalleryTextResponseParams]) -> str: ...
    @overload
    async def autographfacts_gallery(self, **params: Unpack[PsaAutographfactsGalleryDefaultParams]) -> PsaAutographfactsGalleryResponse: ...
    @overload
    async def autographfacts_subject(self, **params: Unpack[PsaAutographfactsSubjectStreamParams]) -> BinaryIO: ...
    @overload
    async def autographfacts_subject(self, **params: Unpack[PsaAutographfactsSubjectTextResponseParams]) -> str: ...
    @overload
    async def autographfacts_subject(self, **params: Unpack[PsaAutographfactsSubjectDefaultParams]) -> PsaAutographfactsSubjectResponse: ...
    @overload
    async def autographfacts_subjects(self, **params: Unpack[PsaAutographfactsSubjectsStreamParams]) -> BinaryIO: ...
    @overload
    async def autographfacts_subjects(self, **params: Unpack[PsaAutographfactsSubjectsTextResponseParams]) -> str: ...
    @overload
    async def autographfacts_subjects(self, **params: Unpack[PsaAutographfactsSubjectsDefaultParams]) -> PsaAutographfactsSubjectsResponse: ...
    @overload
    async def cardfacts_card(self, **params: Unpack[PsaCardfactsCardStreamParams]) -> BinaryIO: ...
    @overload
    async def cardfacts_card(self, **params: Unpack[PsaCardfactsCardTextResponseParams]) -> str: ...
    @overload
    async def cardfacts_card(self, **params: Unpack[PsaCardfactsCardDefaultParams]) -> PsaCardfactsCardResponse: ...
    @overload
    async def cardfacts_categories(self, **params: Unpack[PsaCardfactsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def cardfacts_categories(self, **params: Unpack[PsaCardfactsCategoriesTextResponseParams]) -> str: ...
    @overload
    async def cardfacts_categories(self, **params: Unpack[PsaCardfactsCategoriesDefaultParams]) -> PsaCardfactsCategoriesResponse: ...
    @overload
    async def cardfacts_checklist(self, **params: Unpack[PsaCardfactsChecklistStreamParams]) -> BinaryIO: ...
    @overload
    async def cardfacts_checklist(self, **params: Unpack[PsaCardfactsChecklistTextResponseParams]) -> str: ...
    @overload
    async def cardfacts_checklist(self, **params: Unpack[PsaCardfactsChecklistDefaultParams]) -> PsaCardfactsChecklistResponse: ...
    @overload
    async def cardfacts_population(self, **params: Unpack[PsaCardfactsPopulationStreamParams]) -> BinaryIO: ...
    @overload
    async def cardfacts_population(self, **params: Unpack[PsaCardfactsPopulationTextResponseParams]) -> str: ...
    @overload
    async def cardfacts_population(self, **params: Unpack[PsaCardfactsPopulationDefaultParams]) -> PsaCardfactsPopulationResponse: ...
    @overload
    async def cardfacts_sets(self, **params: Unpack[PsaCardfactsSetsStreamParams]) -> BinaryIO: ...
    @overload
    async def cardfacts_sets(self, **params: Unpack[PsaCardfactsSetsTextResponseParams]) -> str: ...
    @overload
    async def cardfacts_sets(self, **params: Unpack[PsaCardfactsSetsDefaultParams]) -> PsaCardfactsSetsResponse: ...
    @overload
    async def cert_lookup(self, **params: Unpack[PsaCertLookupStreamParams]) -> BinaryIO: ...
    @overload
    async def cert_lookup(self, **params: Unpack[PsaCertLookupTextResponseParams]) -> str: ...
    @overload
    async def cert_lookup(self, **params: Unpack[PsaCertLookupDefaultParams]) -> PsaCertLookupResponse: ...
    @overload
    async def price_guide_categories(self, **params: Unpack[PsaPriceGuideCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def price_guide_categories(self, **params: Unpack[PsaPriceGuideCategoriesTextResponseParams]) -> str: ...
    @overload
    async def price_guide_categories(self, **params: Unpack[PsaPriceGuideCategoriesDefaultParams]) -> PsaPriceGuideCategoriesResponse: ...
    @overload
    async def price_guide_search(self, **params: Unpack[PsaPriceGuideSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def price_guide_search(self, **params: Unpack[PsaPriceGuideSearchTextResponseParams]) -> str: ...
    @overload
    async def price_guide_search(self, **params: Unpack[PsaPriceGuideSearchDefaultParams]) -> PsaPriceGuideSearchResponse: ...
    @overload
    async def price_guide_set(self, **params: Unpack[PsaPriceGuideSetStreamParams]) -> BinaryIO: ...
    @overload
    async def price_guide_set(self, **params: Unpack[PsaPriceGuideSetTextResponseParams]) -> str: ...
    @overload
    async def price_guide_set(self, **params: Unpack[PsaPriceGuideSetDefaultParams]) -> PsaPriceGuideSetResponse: ...
    @overload
    async def price_guide_sets(self, **params: Unpack[PsaPriceGuideSetsStreamParams]) -> BinaryIO: ...
    @overload
    async def price_guide_sets(self, **params: Unpack[PsaPriceGuideSetsTextResponseParams]) -> str: ...
    @overload
    async def price_guide_sets(self, **params: Unpack[PsaPriceGuideSetsDefaultParams]) -> PsaPriceGuideSetsResponse: ...
    @overload
    async def probatfacts_categories(self, **params: Unpack[PsaProbatfactsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def probatfacts_categories(self, **params: Unpack[PsaProbatfactsCategoriesTextResponseParams]) -> str: ...
    @overload
    async def probatfacts_categories(self, **params: Unpack[PsaProbatfactsCategoriesDefaultParams]) -> PsaProbatfactsCategoriesResponse: ...
    @overload
    async def probatfacts_gallery(self, **params: Unpack[PsaProbatfactsGalleryStreamParams]) -> BinaryIO: ...
    @overload
    async def probatfacts_gallery(self, **params: Unpack[PsaProbatfactsGalleryTextResponseParams]) -> str: ...
    @overload
    async def probatfacts_gallery(self, **params: Unpack[PsaProbatfactsGalleryDefaultParams]) -> PsaProbatfactsGalleryResponse: ...
    @overload
    async def probatfacts_subject(self, **params: Unpack[PsaProbatfactsSubjectStreamParams]) -> BinaryIO: ...
    @overload
    async def probatfacts_subject(self, **params: Unpack[PsaProbatfactsSubjectTextResponseParams]) -> str: ...
    @overload
    async def probatfacts_subject(self, **params: Unpack[PsaProbatfactsSubjectDefaultParams]) -> PsaProbatfactsSubjectResponse: ...
    @overload
    async def probatfacts_subjects(self, **params: Unpack[PsaProbatfactsSubjectsStreamParams]) -> BinaryIO: ...
    @overload
    async def probatfacts_subjects(self, **params: Unpack[PsaProbatfactsSubjectsTextResponseParams]) -> str: ...
    @overload
    async def probatfacts_subjects(self, **params: Unpack[PsaProbatfactsSubjectsDefaultParams]) -> PsaProbatfactsSubjectsResponse: ...
    @overload
    async def ticketfacts_categories(self, **params: Unpack[PsaTicketfactsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def ticketfacts_categories(self, **params: Unpack[PsaTicketfactsCategoriesTextResponseParams]) -> str: ...
    @overload
    async def ticketfacts_categories(self, **params: Unpack[PsaTicketfactsCategoriesDefaultParams]) -> PsaTicketfactsCategoriesResponse: ...
    @overload
    async def ticketfacts_gallery(self, **params: Unpack[PsaTicketfactsGalleryStreamParams]) -> BinaryIO: ...
    @overload
    async def ticketfacts_gallery(self, **params: Unpack[PsaTicketfactsGalleryTextResponseParams]) -> str: ...
    @overload
    async def ticketfacts_gallery(self, **params: Unpack[PsaTicketfactsGalleryDefaultParams]) -> PsaTicketfactsGalleryResponse: ...
    @overload
    async def ticketfacts_population(self, **params: Unpack[PsaTicketfactsPopulationStreamParams]) -> BinaryIO: ...
    @overload
    async def ticketfacts_population(self, **params: Unpack[PsaTicketfactsPopulationTextResponseParams]) -> str: ...
    @overload
    async def ticketfacts_population(self, **params: Unpack[PsaTicketfactsPopulationDefaultParams]) -> PsaTicketfactsPopulationResponse: ...
    @overload
    async def ticketfacts_prices(self, **params: Unpack[PsaTicketfactsPricesStreamParams]) -> BinaryIO: ...
    @overload
    async def ticketfacts_prices(self, **params: Unpack[PsaTicketfactsPricesTextResponseParams]) -> str: ...
    @overload
    async def ticketfacts_prices(self, **params: Unpack[PsaTicketfactsPricesDefaultParams]) -> PsaTicketfactsPricesResponse: ...
    @overload
    async def ticketfacts_subject(self, **params: Unpack[PsaTicketfactsSubjectStreamParams]) -> BinaryIO: ...
    @overload
    async def ticketfacts_subject(self, **params: Unpack[PsaTicketfactsSubjectTextResponseParams]) -> str: ...
    @overload
    async def ticketfacts_subject(self, **params: Unpack[PsaTicketfactsSubjectDefaultParams]) -> PsaTicketfactsSubjectResponse: ...
    @overload
    async def ticketfacts_subjects(self, **params: Unpack[PsaTicketfactsSubjectsStreamParams]) -> BinaryIO: ...
    @overload
    async def ticketfacts_subjects(self, **params: Unpack[PsaTicketfactsSubjectsTextResponseParams]) -> str: ...
    @overload
    async def ticketfacts_subjects(self, **params: Unpack[PsaTicketfactsSubjectsDefaultParams]) -> PsaTicketfactsSubjectsResponse: ...

PsaAutographfactsCategoriesDefaultParams = TypedDict('PsaAutographfactsCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

PsaAutographfactsCategoriesTextResponseParams = TypedDict('PsaAutographfactsCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

PsaAutographfactsCategoriesStreamParams = TypedDict('PsaAutographfactsCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

PsaAutographfactsGalleryDefaultParams = TypedDict('PsaAutographfactsGalleryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'subject_id': Required[str],
}, total=False)

PsaAutographfactsGalleryTextResponseParams = TypedDict('PsaAutographfactsGalleryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'subject_id': Required[str],
}, total=False)

PsaAutographfactsGalleryStreamParams = TypedDict('PsaAutographfactsGalleryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'subject_id': Required[str],
}, total=False)

PsaAutographfactsSubjectDefaultParams = TypedDict('PsaAutographfactsSubjectDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'subject_id': Required[str],
}, total=False)

PsaAutographfactsSubjectTextResponseParams = TypedDict('PsaAutographfactsSubjectTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'subject_id': Required[str],
}, total=False)

PsaAutographfactsSubjectStreamParams = TypedDict('PsaAutographfactsSubjectStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'subject_id': Required[str],
}, total=False)

PsaAutographfactsSubjectsDefaultParams = TypedDict('PsaAutographfactsSubjectsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'category_id': Required[int],
}, total=False)

PsaAutographfactsSubjectsTextResponseParams = TypedDict('PsaAutographfactsSubjectsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'category_id': Required[int],
}, total=False)

PsaAutographfactsSubjectsStreamParams = TypedDict('PsaAutographfactsSubjectsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'category_id': Required[int],
}, total=False)

PsaCardfactsCardDefaultParams = TypedDict('PsaCardfactsCardDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'card_id': Required[str],
}, total=False)

PsaCardfactsCardTextResponseParams = TypedDict('PsaCardfactsCardTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'card_id': Required[str],
}, total=False)

PsaCardfactsCardStreamParams = TypedDict('PsaCardfactsCardStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'card_id': Required[str],
}, total=False)

PsaCardfactsCategoriesDefaultParams = TypedDict('PsaCardfactsCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

PsaCardfactsCategoriesTextResponseParams = TypedDict('PsaCardfactsCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

PsaCardfactsCategoriesStreamParams = TypedDict('PsaCardfactsCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

PsaCardfactsChecklistDefaultParams = TypedDict('PsaCardfactsChecklistDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'set_id': Required[str],
}, total=False)

PsaCardfactsChecklistTextResponseParams = TypedDict('PsaCardfactsChecklistTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'set_id': Required[str],
}, total=False)

PsaCardfactsChecklistStreamParams = TypedDict('PsaCardfactsChecklistStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'set_id': Required[str],
}, total=False)

PsaCardfactsPopulationDefaultParams = TypedDict('PsaCardfactsPopulationDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

PsaCardfactsPopulationTextResponseParams = TypedDict('PsaCardfactsPopulationTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

PsaCardfactsPopulationStreamParams = TypedDict('PsaCardfactsPopulationStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

PsaCardfactsSetsDefaultParams = TypedDict('PsaCardfactsSetsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'category_id': Required[int],
}, total=False)

PsaCardfactsSetsTextResponseParams = TypedDict('PsaCardfactsSetsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'category_id': Required[int],
}, total=False)

PsaCardfactsSetsStreamParams = TypedDict('PsaCardfactsSetsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'category_id': Required[int],
}, total=False)

PsaCertLookupDefaultParams = TypedDict('PsaCertLookupDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'cert_number': Required[str],
}, total=False)

PsaCertLookupTextResponseParams = TypedDict('PsaCertLookupTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'cert_number': Required[str],
}, total=False)

PsaCertLookupStreamParams = TypedDict('PsaCertLookupStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'cert_number': Required[str],
}, total=False)

PsaPriceGuideCategoriesDefaultParams = TypedDict('PsaPriceGuideCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

PsaPriceGuideCategoriesTextResponseParams = TypedDict('PsaPriceGuideCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

PsaPriceGuideCategoriesStreamParams = TypedDict('PsaPriceGuideCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

PsaPriceGuideSearchDefaultParams = TypedDict('PsaPriceGuideSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

PsaPriceGuideSearchTextResponseParams = TypedDict('PsaPriceGuideSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

PsaPriceGuideSearchStreamParams = TypedDict('PsaPriceGuideSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

PsaPriceGuideSetDefaultParams = TypedDict('PsaPriceGuideSetDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'category_path': Required[str],
    'set_path': Required[str],
    'set_id': Required[str],
}, total=False)

PsaPriceGuideSetTextResponseParams = TypedDict('PsaPriceGuideSetTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'category_path': Required[str],
    'set_path': Required[str],
    'set_id': Required[str],
}, total=False)

PsaPriceGuideSetStreamParams = TypedDict('PsaPriceGuideSetStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'category_path': Required[str],
    'set_path': Required[str],
    'set_id': Required[str],
}, total=False)

PsaPriceGuideSetsDefaultParams = TypedDict('PsaPriceGuideSetsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
    'category_path': NotRequired[Literal['baseball-card-values', 'basketball-card-values', 'boxing-card-values', 'football-card-values', 'golf-card-values', 'hockey-card-values', 'soccer-card-values', 'non-sports-tcg-card-values', 'racing-card-values', 'sports-ticket-values', 'tennis-card-values', 'unopened-pack-values', 'presidential-autograph-values', 'sports-autograph-values', 'game-used-bat-values', 'graded-baseball-values']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

PsaPriceGuideSetsTextResponseParams = TypedDict('PsaPriceGuideSetsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
    'category_path': NotRequired[Literal['baseball-card-values', 'basketball-card-values', 'boxing-card-values', 'football-card-values', 'golf-card-values', 'hockey-card-values', 'soccer-card-values', 'non-sports-tcg-card-values', 'racing-card-values', 'sports-ticket-values', 'tennis-card-values', 'unopened-pack-values', 'presidential-autograph-values', 'sports-autograph-values', 'game-used-bat-values', 'graded-baseball-values']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

PsaPriceGuideSetsStreamParams = TypedDict('PsaPriceGuideSetsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
    'category_path': NotRequired[Literal['baseball-card-values', 'basketball-card-values', 'boxing-card-values', 'football-card-values', 'golf-card-values', 'hockey-card-values', 'soccer-card-values', 'non-sports-tcg-card-values', 'racing-card-values', 'sports-ticket-values', 'tennis-card-values', 'unopened-pack-values', 'presidential-autograph-values', 'sports-autograph-values', 'game-used-bat-values', 'graded-baseball-values']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

PsaProbatfactsCategoriesDefaultParams = TypedDict('PsaProbatfactsCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

PsaProbatfactsCategoriesTextResponseParams = TypedDict('PsaProbatfactsCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

PsaProbatfactsCategoriesStreamParams = TypedDict('PsaProbatfactsCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

PsaProbatfactsGalleryDefaultParams = TypedDict('PsaProbatfactsGalleryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'subject_id': Required[str],
}, total=False)

PsaProbatfactsGalleryTextResponseParams = TypedDict('PsaProbatfactsGalleryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'subject_id': Required[str],
}, total=False)

PsaProbatfactsGalleryStreamParams = TypedDict('PsaProbatfactsGalleryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'subject_id': Required[str],
}, total=False)

PsaProbatfactsSubjectDefaultParams = TypedDict('PsaProbatfactsSubjectDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'subject_id': Required[str],
}, total=False)

PsaProbatfactsSubjectTextResponseParams = TypedDict('PsaProbatfactsSubjectTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'subject_id': Required[str],
}, total=False)

PsaProbatfactsSubjectStreamParams = TypedDict('PsaProbatfactsSubjectStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'subject_id': Required[str],
}, total=False)

PsaProbatfactsSubjectsDefaultParams = TypedDict('PsaProbatfactsSubjectsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'category_id': Required[int],
}, total=False)

PsaProbatfactsSubjectsTextResponseParams = TypedDict('PsaProbatfactsSubjectsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'category_id': Required[int],
}, total=False)

PsaProbatfactsSubjectsStreamParams = TypedDict('PsaProbatfactsSubjectsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'category_id': Required[int],
}, total=False)

PsaTicketfactsCategoriesDefaultParams = TypedDict('PsaTicketfactsCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

PsaTicketfactsCategoriesTextResponseParams = TypedDict('PsaTicketfactsCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

PsaTicketfactsCategoriesStreamParams = TypedDict('PsaTicketfactsCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

PsaTicketfactsGalleryDefaultParams = TypedDict('PsaTicketfactsGalleryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'subject_id': Required[str],
}, total=False)

PsaTicketfactsGalleryTextResponseParams = TypedDict('PsaTicketfactsGalleryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'subject_id': Required[str],
}, total=False)

PsaTicketfactsGalleryStreamParams = TypedDict('PsaTicketfactsGalleryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'subject_id': Required[str],
}, total=False)

PsaTicketfactsPopulationDefaultParams = TypedDict('PsaTicketfactsPopulationDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

PsaTicketfactsPopulationTextResponseParams = TypedDict('PsaTicketfactsPopulationTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

PsaTicketfactsPopulationStreamParams = TypedDict('PsaTicketfactsPopulationStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

PsaTicketfactsPricesDefaultParams = TypedDict('PsaTicketfactsPricesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

PsaTicketfactsPricesTextResponseParams = TypedDict('PsaTicketfactsPricesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

PsaTicketfactsPricesStreamParams = TypedDict('PsaTicketfactsPricesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

PsaTicketfactsSubjectDefaultParams = TypedDict('PsaTicketfactsSubjectDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'subject_id': Required[str],
}, total=False)

PsaTicketfactsSubjectTextResponseParams = TypedDict('PsaTicketfactsSubjectTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'subject_id': Required[str],
}, total=False)

PsaTicketfactsSubjectStreamParams = TypedDict('PsaTicketfactsSubjectStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'subject_id': Required[str],
}, total=False)

PsaTicketfactsSubjectsDefaultParams = TypedDict('PsaTicketfactsSubjectsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'category_id': Required[int],
}, total=False)

PsaTicketfactsSubjectsTextResponseParams = TypedDict('PsaTicketfactsSubjectsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'category_id': Required[int],
}, total=False)

PsaTicketfactsSubjectsStreamParams = TypedDict('PsaTicketfactsSubjectsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'category_id': Required[int],
}, total=False)
