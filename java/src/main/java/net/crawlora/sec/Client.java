package net.crawlora.sec;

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

/** Client for the SEC EDGAR endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 10;
    public static final List<String> OPERATION_IDS = List.of(
            "sec-company-intelligence",
            "sec-company-search",
            "sec-company-submissions",
            "sec-filing",
            "sec-filing-sections",
            "sec-financials",
            "sec-frames",
            "sec-full-text-search",
            "sec-insider",
            "sec-institutional-holdings"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("sec-company-intelligence", new Operation("sec-company-intelligence", "GET", "/sec/company/intelligence", Map.ofEntries(Map.entry("cik", new Param("cik", "query", false, "string", List.of(), "csv")), Map.entry("ticker", new Param("ticker", "query", false, "string", List.of(), "csv")), Map.entry("enrich", new Param("enrich", "query", false, "string", List.of("market", "news", "hiring"), "csv")), Map.entry("ats", new Param("ats", "query", false, "string", List.of("greenhouse", "lever", "ashby", "workday", "smartrecruiters"), "csv")), Map.entry("careers_slug", new Param("careers_slug", "query", false, "string", List.of(), "csv")), Map.entry("tenant", new Param("tenant", "query", false, "string", List.of(), "csv")), Map.entry("datacenter", new Param("datacenter", "query", false, "string", List.of(), "csv")), Map.entry("site", new Param("site", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("sec-company-search", new Operation("sec-company-search", "GET", "/sec/company/search", Map.ofEntries(Map.entry("q", new Param("q", "query", true, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("sec-company-submissions", new Operation("sec-company-submissions", "GET", "/sec/company/submissions", Map.ofEntries(Map.entry("cik", new Param("cik", "query", false, "string", List.of(), "csv")), Map.entry("ticker", new Param("ticker", "query", false, "string", List.of(), "csv")), Map.entry("form", new Param("form", "query", false, "string", List.of(), "csv")), Map.entry("from", new Param("from", "query", false, "string", List.of(), "csv")), Map.entry("to", new Param("to", "query", false, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("sec-filing", new Operation("sec-filing", "GET", "/sec/filing", Map.ofEntries(Map.entry("cik", new Param("cik", "query", false, "string", List.of(), "csv")), Map.entry("ticker", new Param("ticker", "query", false, "string", List.of(), "csv")), Map.entry("accession", new Param("accession", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("sec-filing-sections", new Operation("sec-filing-sections", "GET", "/sec/filing/sections", Map.ofEntries(Map.entry("cik", new Param("cik", "query", false, "string", List.of(), "csv")), Map.entry("ticker", new Param("ticker", "query", false, "string", List.of(), "csv")), Map.entry("accession", new Param("accession", "query", true, "string", List.of(), "csv")), Map.entry("items", new Param("items", "query", false, "string", List.of(), "csv")), Map.entry("max_chars", new Param("max_chars", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("sec-financials", new Operation("sec-financials", "GET", "/sec/financials", Map.ofEntries(Map.entry("cik", new Param("cik", "query", false, "string", List.of(), "csv")), Map.entry("ticker", new Param("ticker", "query", false, "string", List.of(), "csv")), Map.entry("statement", new Param("statement", "query", false, "string", List.of("income", "balance", "cash_flow"), "csv")), Map.entry("period", new Param("period", "query", false, "string", List.of("annual", "quarterly"), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("sec-frames", new Operation("sec-frames", "GET", "/sec/frames", Map.ofEntries(Map.entry("concept", new Param("concept", "query", true, "string", List.of(), "csv")), Map.entry("period", new Param("period", "query", true, "string", List.of(), "csv")), Map.entry("unit", new Param("unit", "query", false, "string", List.of(), "csv")), Map.entry("taxonomy", new Param("taxonomy", "query", false, "string", List.of("dei", "ifrs-full", "srt", "us-gaap"), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("sec-full-text-search", new Operation("sec-full-text-search", "GET", "/sec/full-text-search", Map.ofEntries(Map.entry("q", new Param("q", "query", true, "string", List.of(), "csv")), Map.entry("forms", new Param("forms", "query", false, "string", List.of(), "csv")), Map.entry("from", new Param("from", "query", false, "string", List.of(), "csv")), Map.entry("to", new Param("to", "query", false, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("sec-insider", new Operation("sec-insider", "GET", "/sec/insider", Map.ofEntries(Map.entry("cik", new Param("cik", "query", false, "string", List.of(), "csv")), Map.entry("ticker", new Param("ticker", "query", false, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("sec-institutional-holdings", new Operation("sec-institutional-holdings", "GET", "/sec/institutional-holdings", Map.ofEntries(Map.entry("cik", new Param("cik", "query", true, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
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
        if (operation == null) throw new IllegalArgumentException("unknown SEC EDGAR operation: " + operationId);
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

    public Object companyIntelligence(Map<String, ?> params) { return request("sec-company-intelligence", params); }
    public Object companySearch(Map<String, ?> params) { return request("sec-company-search", params); }
    public Object companySubmissions(Map<String, ?> params) { return request("sec-company-submissions", params); }
    public Object filing(Map<String, ?> params) { return request("sec-filing", params); }
    public Object filingSections(Map<String, ?> params) { return request("sec-filing-sections", params); }
    public Object financials(Map<String, ?> params) { return request("sec-financials", params); }
    public Object frames(Map<String, ?> params) { return request("sec-frames", params); }
    public Object fullTextSearch(Map<String, ?> params) { return request("sec-full-text-search", params); }
    public Object insider(Map<String, ?> params) { return request("sec-insider", params); }
    public Object institutionalHoldings(Map<String, ?> params) { return request("sec-institutional-holdings", params); }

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
