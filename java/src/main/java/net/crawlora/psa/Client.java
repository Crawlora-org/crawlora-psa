package net.crawlora.psa;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the PSA endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 24;
    public static final List<String> OPERATION_IDS = List.of(
            "psa-autographfacts-categories",
            "psa-autographfacts-gallery",
            "psa-autographfacts-subject",
            "psa-autographfacts-subjects",
            "psa-cardfacts-card",
            "psa-cardfacts-categories",
            "psa-cardfacts-checklist",
            "psa-cardfacts-population",
            "psa-cardfacts-sets",
            "psa-cert-lookup",
            "psa-price-guide-categories",
            "psa-price-guide-search",
            "psa-price-guide-set",
            "psa-price-guide-sets",
            "psa-probatfacts-categories",
            "psa-probatfacts-gallery",
            "psa-probatfacts-subject",
            "psa-probatfacts-subjects",
            "psa-ticketfacts-categories",
            "psa-ticketfacts-gallery",
            "psa-ticketfacts-population",
            "psa-ticketfacts-prices",
            "psa-ticketfacts-subject",
            "psa-ticketfacts-subjects"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("psa-autographfacts-categories", new Operation("psa-autographfacts-categories", "GET", "/psa/autographfacts/categories", Map.of(), List.of("application/json")));
        operations.put("psa-autographfacts-gallery", new Operation("psa-autographfacts-gallery", "GET", "/psa/autographfacts/gallery", Map.ofEntries(Map.entry("subject_id", new Param("subject_id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("psa-autographfacts-subject", new Operation("psa-autographfacts-subject", "GET", "/psa/autographfacts/subject", Map.ofEntries(Map.entry("subject_id", new Param("subject_id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("psa-autographfacts-subjects", new Operation("psa-autographfacts-subjects", "GET", "/psa/autographfacts/subjects", Map.ofEntries(Map.entry("category_id", new Param("category_id", "query", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("psa-cardfacts-card", new Operation("psa-cardfacts-card", "GET", "/psa/cardfacts/card", Map.ofEntries(Map.entry("card_id", new Param("card_id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("psa-cardfacts-categories", new Operation("psa-cardfacts-categories", "GET", "/psa/cardfacts/categories", Map.of(), List.of("application/json")));
        operations.put("psa-cardfacts-checklist", new Operation("psa-cardfacts-checklist", "GET", "/psa/cardfacts/checklist", Map.ofEntries(Map.entry("set_id", new Param("set_id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("psa-cardfacts-population", new Operation("psa-cardfacts-population", "GET", "/psa/cardfacts/population", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("psa-cardfacts-sets", new Operation("psa-cardfacts-sets", "GET", "/psa/cardfacts/sets", Map.ofEntries(Map.entry("category_id", new Param("category_id", "query", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("psa-cert-lookup", new Operation("psa-cert-lookup", "GET", "/psa/cert-lookup", Map.ofEntries(Map.entry("cert_number", new Param("cert_number", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("psa-price-guide-categories", new Operation("psa-price-guide-categories", "GET", "/psa/price-guide/categories", Map.of(), List.of("application/json")));
        operations.put("psa-price-guide-search", new Operation("psa-price-guide-search", "GET", "/psa/price-guide/search", Map.ofEntries(Map.entry("query", new Param("query", "query", true, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("page_size", new Param("page_size", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("psa-price-guide-set", new Operation("psa-price-guide-set", "GET", "/psa/price-guide/set", Map.ofEntries(Map.entry("category_path", new Param("category_path", "query", true, "string", List.of(), "csv")), Map.entry("set_path", new Param("set_path", "query", true, "string", List.of(), "csv")), Map.entry("set_id", new Param("set_id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("psa-price-guide-sets", new Operation("psa-price-guide-sets", "GET", "/psa/price-guide/sets", Map.ofEntries(Map.entry("query", new Param("query", "query", true, "string", List.of(), "csv")), Map.entry("category_path", new Param("category_path", "query", false, "string", List.of("baseball-card-values", "basketball-card-values", "boxing-card-values", "football-card-values", "golf-card-values", "hockey-card-values", "soccer-card-values", "non-sports-tcg-card-values", "racing-card-values", "sports-ticket-values", "tennis-card-values", "unopened-pack-values", "presidential-autograph-values", "sports-autograph-values", "game-used-bat-values", "graded-baseball-values"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("page_size", new Param("page_size", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("psa-probatfacts-categories", new Operation("psa-probatfacts-categories", "GET", "/psa/probatfacts/categories", Map.of(), List.of("application/json")));
        operations.put("psa-probatfacts-gallery", new Operation("psa-probatfacts-gallery", "GET", "/psa/probatfacts/gallery", Map.ofEntries(Map.entry("subject_id", new Param("subject_id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("psa-probatfacts-subject", new Operation("psa-probatfacts-subject", "GET", "/psa/probatfacts/subject", Map.ofEntries(Map.entry("subject_id", new Param("subject_id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("psa-probatfacts-subjects", new Operation("psa-probatfacts-subjects", "GET", "/psa/probatfacts/subjects", Map.ofEntries(Map.entry("category_id", new Param("category_id", "query", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("psa-ticketfacts-categories", new Operation("psa-ticketfacts-categories", "GET", "/psa/ticketfacts/categories", Map.of(), List.of("application/json")));
        operations.put("psa-ticketfacts-gallery", new Operation("psa-ticketfacts-gallery", "GET", "/psa/ticketfacts/gallery", Map.ofEntries(Map.entry("subject_id", new Param("subject_id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("psa-ticketfacts-population", new Operation("psa-ticketfacts-population", "GET", "/psa/ticketfacts/population", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("psa-ticketfacts-prices", new Operation("psa-ticketfacts-prices", "GET", "/psa/ticketfacts/prices", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("psa-ticketfacts-subject", new Operation("psa-ticketfacts-subject", "GET", "/psa/ticketfacts/subject", Map.ofEntries(Map.entry("subject_id", new Param("subject_id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("psa-ticketfacts-subjects", new Operation("psa-ticketfacts-subjects", "GET", "/psa/ticketfacts/subjects", Map.ofEntries(Map.entry("category_id", new Param("category_id", "query", true, "integer", List.of(), "csv"))), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown PSA operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        boolean hasBodyParam = !operation.bodyParam().isEmpty();
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (hasBodyParam) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (hasBodyParam) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else if (post) {
            builder.POST(HttpRequest.BodyPublishers.noBody());
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object autographfactsCategories(Map<String, ?> params) { return request("psa-autographfacts-categories", params); }
    public Object autographfactsGallery(Map<String, ?> params) { return request("psa-autographfacts-gallery", params); }
    public Object autographfactsSubject(Map<String, ?> params) { return request("psa-autographfacts-subject", params); }
    public Object autographfactsSubjects(Map<String, ?> params) { return request("psa-autographfacts-subjects", params); }
    public Object cardfactsCard(Map<String, ?> params) { return request("psa-cardfacts-card", params); }
    public Object cardfactsCategories(Map<String, ?> params) { return request("psa-cardfacts-categories", params); }
    public Object cardfactsChecklist(Map<String, ?> params) { return request("psa-cardfacts-checklist", params); }
    public Object cardfactsPopulation(Map<String, ?> params) { return request("psa-cardfacts-population", params); }
    public Object cardfactsSets(Map<String, ?> params) { return request("psa-cardfacts-sets", params); }
    public Object certLookup(Map<String, ?> params) { return request("psa-cert-lookup", params); }
    public Object priceGuideCategories(Map<String, ?> params) { return request("psa-price-guide-categories", params); }
    public Object priceGuideSearch(Map<String, ?> params) { return request("psa-price-guide-search", params); }
    public Object priceGuideSet(Map<String, ?> params) { return request("psa-price-guide-set", params); }
    public Object priceGuideSets(Map<String, ?> params) { return request("psa-price-guide-sets", params); }
    public Object probatfactsCategories(Map<String, ?> params) { return request("psa-probatfacts-categories", params); }
    public Object probatfactsGallery(Map<String, ?> params) { return request("psa-probatfacts-gallery", params); }
    public Object probatfactsSubject(Map<String, ?> params) { return request("psa-probatfacts-subject", params); }
    public Object probatfactsSubjects(Map<String, ?> params) { return request("psa-probatfacts-subjects", params); }
    public Object ticketfactsCategories(Map<String, ?> params) { return request("psa-ticketfacts-categories", params); }
    public Object ticketfactsGallery(Map<String, ?> params) { return request("psa-ticketfacts-gallery", params); }
    public Object ticketfactsPopulation(Map<String, ?> params) { return request("psa-ticketfacts-population", params); }
    public Object ticketfactsPrices(Map<String, ?> params) { return request("psa-ticketfacts-prices", params); }
    public Object ticketfactsSubject(Map<String, ?> params) { return request("psa-ticketfacts-subject", params); }
    public Object ticketfactsSubjects(Map<String, ?> params) { return request("psa-ticketfacts-subjects", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
