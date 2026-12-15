<?php

declare(strict_types=1);

namespace Crawlora\Psa;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'psa';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 24;
    public const OPERATION_IDS = ["psa-autographfacts-categories", "psa-autographfacts-gallery", "psa-autographfacts-subject", "psa-autographfacts-subjects", "psa-cardfacts-card", "psa-cardfacts-categories", "psa-cardfacts-checklist", "psa-cardfacts-population", "psa-cardfacts-sets", "psa-cert-lookup", "psa-price-guide-categories", "psa-price-guide-search", "psa-price-guide-set", "psa-price-guide-sets", "psa-probatfacts-categories", "psa-probatfacts-gallery", "psa-probatfacts-subject", "psa-probatfacts-subjects", "psa-ticketfacts-categories", "psa-ticketfacts-gallery", "psa-ticketfacts-population", "psa-ticketfacts-prices", "psa-ticketfacts-subject", "psa-ticketfacts-subjects"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"psa-autographfacts-categories": {"bodyParam": null, "bodyRequired": false, "id": "psa-autographfacts-categories", "method": "GET", "params": [], "path": "/psa/autographfacts/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "psa-autographfacts-gallery": {"bodyParam": null, "bodyRequired": false, "id": "psa-autographfacts-gallery", "method": "GET", "params": [{"description": "Numeric subject id, from a psa-autographfacts-subjects result", "in": "query", "name": "subject_id", "required": true, "type": "string", "x-example": "1"}], "path": "/psa/autographfacts/gallery", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "subject_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "psa-autographfacts-subject": {"bodyParam": null, "bodyRequired": false, "id": "psa-autographfacts-subject", "method": "GET", "params": [{"description": "Numeric subject id, from a psa-autographfacts-subjects result", "in": "query", "name": "subject_id", "required": true, "type": "string", "x-example": "1"}], "path": "/psa/autographfacts/subject", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "subject_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "psa-autographfacts-subjects": {"bodyParam": null, "bodyRequired": false, "id": "psa-autographfacts-subjects", "method": "GET", "params": [{"description": "Category id, from psa-autographfacts-categories", "in": "query", "name": "category_id", "required": true, "type": "integer", "x-example": 4}], "path": "/psa/autographfacts/subjects", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category_id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "psa-cardfacts-card": {"bodyParam": null, "bodyRequired": false, "id": "psa-cardfacts-card", "method": "GET", "params": [{"description": "Numeric CardFacts card id, e.g. 48881", "in": "query", "name": "card_id", "required": true, "type": "string", "x-example": "48881"}], "path": "/psa/cardfacts/card", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "card_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "psa-cardfacts-categories": {"bodyParam": null, "bodyRequired": false, "id": "psa-cardfacts-categories", "method": "GET", "params": [], "path": "/psa/cardfacts/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "psa-cardfacts-checklist": {"bodyParam": null, "bodyRequired": false, "id": "psa-cardfacts-checklist", "method": "GET", "params": [{"description": "Numeric set id, from a psa-cardfacts-sets result", "in": "query", "name": "set_id", "required": true, "type": "string", "x-example": "34071"}], "path": "/psa/cardfacts/checklist", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "set_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "psa-cardfacts-population": {"bodyParam": null, "bodyRequired": false, "id": "psa-cardfacts-population", "method": "GET", "params": [{"description": "Numeric CardFacts card id, e.g. 48881", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "48881"}], "path": "/psa/cardfacts/population", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "psa-cardfacts-sets": {"bodyParam": null, "bodyRequired": false, "id": "psa-cardfacts-sets", "method": "GET", "params": [{"description": "Category id, from psa-cardfacts-categories", "in": "query", "name": "category_id", "required": true, "type": "integer", "x-example": 13}], "path": "/psa/cardfacts/sets", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category_id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "psa-cert-lookup": {"bodyParam": null, "bodyRequired": false, "id": "psa-cert-lookup", "method": "GET", "params": [{"description": "PSA certification number, numeric, e.g. \\", "in": "query", "name": "cert_number", "required": true, "type": "string", "x-example": "125866845"}], "path": "/psa/cert-lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cert_number", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "psa-price-guide-categories": {"bodyParam": null, "bodyRequired": false, "id": "psa-price-guide-categories", "method": "GET", "params": [], "path": "/psa/price-guide/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "psa-price-guide-search": {"bodyParam": null, "bodyRequired": false, "id": "psa-price-guide-search", "method": "GET", "params": [{"description": "Free-text search term, e.g. a player/subject name or set name", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "griffey"}, {"description": "One-based result page, default 1", "in": "query", "name": "page", "type": "integer"}, {"description": "Results per page, default 50, max 100", "in": "query", "name": "page_size", "type": "integer"}], "path": "/psa/price-guide/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "psa-price-guide-set": {"bodyParam": null, "bodyRequired": false, "id": "psa-price-guide-set", "method": "GET", "params": [{"description": "Category URL path segment, from psa-price-guide-categories or a psa-price-guide-search result", "in": "query", "name": "category_path", "required": true, "type": "string", "x-example": "baseball-card-values"}, {"description": "Set URL path segment, from a psa-price-guide-search result", "in": "query", "name": "set_path", "required": true, "type": "string", "x-example": "1974-topps"}, {"description": "PSA's own numeric set id, from a psa-price-guide-search result", "in": "query", "name": "set_id", "required": true, "type": "string", "x-example": "1239"}], "path": "/psa/price-guide/set", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category_path", "required": true, "type": "string"}, {"in": "query", "name": "set_path", "required": true, "type": "string"}, {"in": "query", "name": "set_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "psa-price-guide-sets": {"bodyParam": null, "bodyRequired": false, "id": "psa-price-guide-sets", "method": "GET", "params": [{"description": "Set-name search term, e.g. 1974 topps", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "1974 topps"}, {"description": "Restrict to one category. Allowed values: baseball-card-values, basketball-card-values, boxing-card-values, football-card-values, golf-card-values, hockey-card-values, soccer-card-values, non-sports-tcg-card-values, racing-card-values, sports-ticket-values, tennis-card-values, unopened-pack-values, presidential-autograph-values, sports-autograph-values, game-used-bat-values, graded-baseball-values. Default: every category.", "enum": ["baseball-card-values", "basketball-card-values", "boxing-card-values", "football-card-values", "golf-card-values", "hockey-card-values", "soccer-card-values", "non-sports-tcg-card-values", "racing-card-values", "sports-ticket-values", "tennis-card-values", "unopened-pack-values", "presidential-autograph-values", "sports-autograph-values", "game-used-bat-values", "graded-baseball-values"], "in": "query", "name": "category_path", "type": "string"}, {"description": "One-based result page, default 1", "in": "query", "name": "page", "type": "integer"}, {"description": "Sets per page, default 50, max 100", "in": "query", "name": "page_size", "type": "integer"}], "path": "/psa/price-guide/sets", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"enum": ["baseball-card-values", "basketball-card-values", "boxing-card-values", "football-card-values", "golf-card-values", "hockey-card-values", "soccer-card-values", "non-sports-tcg-card-values", "racing-card-values", "sports-ticket-values", "tennis-card-values", "unopened-pack-values", "presidential-autograph-values", "sports-autograph-values", "game-used-bat-values", "graded-baseball-values"], "in": "query", "name": "category_path", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "psa-probatfacts-categories": {"bodyParam": null, "bodyRequired": false, "id": "psa-probatfacts-categories", "method": "GET", "params": [], "path": "/psa/probatfacts/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "psa-probatfacts-gallery": {"bodyParam": null, "bodyRequired": false, "id": "psa-probatfacts-gallery", "method": "GET", "params": [{"description": "Numeric subject id, from a psa-probatfacts-subjects result", "in": "query", "name": "subject_id", "required": true, "type": "string", "x-example": "1490"}], "path": "/psa/probatfacts/gallery", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "subject_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "psa-probatfacts-subject": {"bodyParam": null, "bodyRequired": false, "id": "psa-probatfacts-subject", "method": "GET", "params": [{"description": "Numeric subject id, from a psa-probatfacts-subjects result", "in": "query", "name": "subject_id", "required": true, "type": "string", "x-example": "1490"}], "path": "/psa/probatfacts/subject", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "subject_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "psa-probatfacts-subjects": {"bodyParam": null, "bodyRequired": false, "id": "psa-probatfacts-subjects", "method": "GET", "params": [{"description": "Category id, from psa-probatfacts-categories", "in": "query", "name": "category_id", "required": true, "type": "integer", "x-example": 29}], "path": "/psa/probatfacts/subjects", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category_id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "psa-ticketfacts-categories": {"bodyParam": null, "bodyRequired": false, "id": "psa-ticketfacts-categories", "method": "GET", "params": [], "path": "/psa/ticketfacts/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "psa-ticketfacts-gallery": {"bodyParam": null, "bodyRequired": false, "id": "psa-ticketfacts-gallery", "method": "GET", "params": [{"description": "Numeric subject id, from a psa-ticketfacts-subjects result", "in": "query", "name": "subject_id", "required": true, "type": "string", "x-example": "1147"}], "path": "/psa/ticketfacts/gallery", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "subject_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "psa-ticketfacts-population": {"bodyParam": null, "bodyRequired": false, "id": "psa-ticketfacts-population", "method": "GET", "params": [{"description": "Numeric TicketFacts event id, e.g. 1147 (Super Bowl I)", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "1147"}], "path": "/psa/ticketfacts/population", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "psa-ticketfacts-prices": {"bodyParam": null, "bodyRequired": false, "id": "psa-ticketfacts-prices", "method": "GET", "params": [{"description": "Numeric TicketFacts event id, e.g. 1147 (Super Bowl I)", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "1147"}], "path": "/psa/ticketfacts/prices", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "psa-ticketfacts-subject": {"bodyParam": null, "bodyRequired": false, "id": "psa-ticketfacts-subject", "method": "GET", "params": [{"description": "Numeric subject id, from a psa-ticketfacts-subjects result", "in": "query", "name": "subject_id", "required": true, "type": "string", "x-example": "1147"}], "path": "/psa/ticketfacts/subject", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "subject_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "psa-ticketfacts-subjects": {"bodyParam": null, "bodyRequired": false, "id": "psa-ticketfacts-subjects", "method": "GET", "params": [{"description": "Category id, from psa-ticketfacts-categories", "in": "query", "name": "category_id", "required": true, "type": "integer", "x-example": 21}], "path": "/psa/ticketfacts/subjects", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category_id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-psa-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function autographfacts_categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("psa-autographfacts-categories", $params, $responseType);
    }
    public function autographfacts_gallery(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("psa-autographfacts-gallery", $params, $responseType);
    }
    public function autographfacts_subject(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("psa-autographfacts-subject", $params, $responseType);
    }
    public function autographfacts_subjects(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("psa-autographfacts-subjects", $params, $responseType);
    }
    public function cardfacts_card(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("psa-cardfacts-card", $params, $responseType);
    }
    public function cardfacts_categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("psa-cardfacts-categories", $params, $responseType);
    }
    public function cardfacts_checklist(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("psa-cardfacts-checklist", $params, $responseType);
    }
    public function cardfacts_population(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("psa-cardfacts-population", $params, $responseType);
    }
    public function cardfacts_sets(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("psa-cardfacts-sets", $params, $responseType);
    }
    public function cert_lookup(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("psa-cert-lookup", $params, $responseType);
    }
    public function price_guide_categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("psa-price-guide-categories", $params, $responseType);
    }
    public function price_guide_search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("psa-price-guide-search", $params, $responseType);
    }
    public function price_guide_set(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("psa-price-guide-set", $params, $responseType);
    }
    public function price_guide_sets(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("psa-price-guide-sets", $params, $responseType);
    }
    public function probatfacts_categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("psa-probatfacts-categories", $params, $responseType);
    }
    public function probatfacts_gallery(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("psa-probatfacts-gallery", $params, $responseType);
    }
    public function probatfacts_subject(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("psa-probatfacts-subject", $params, $responseType);
    }
    public function probatfacts_subjects(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("psa-probatfacts-subjects", $params, $responseType);
    }
    public function ticketfacts_categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("psa-ticketfacts-categories", $params, $responseType);
    }
    public function ticketfacts_gallery(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("psa-ticketfacts-gallery", $params, $responseType);
    }
    public function ticketfacts_population(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("psa-ticketfacts-population", $params, $responseType);
    }
    public function ticketfacts_prices(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("psa-ticketfacts-prices", $params, $responseType);
    }
    public function ticketfacts_subject(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("psa-ticketfacts-subject", $params, $responseType);
    }
    public function ticketfacts_subjects(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("psa-ticketfacts-subjects", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
