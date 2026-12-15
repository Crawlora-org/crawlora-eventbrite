package net.crawlora.eventbrite;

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

/** Client for the Eventbrite endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 10;
    public static final List<String> OPERATION_IDS = List.of(
            "eventbrite-collection",
            "eventbrite-event",
            "eventbrite-locations",
            "eventbrite-organizer",
            "eventbrite-organizer-events",
            "eventbrite-organizers",
            "eventbrite-point-of-interest",
            "eventbrite-points-of-interest",
            "eventbrite-search",
            "eventbrite-things-to-do"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("eventbrite-collection", new Operation("eventbrite-collection", "GET", "/eventbrite/collection", Map.ofEntries(Map.entry("collection", new Param("collection", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("eventbrite-event", new Operation("eventbrite-event", "GET", "/eventbrite/event", Map.ofEntries(Map.entry("event_id", new Param("event_id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("eventbrite-locations", new Operation("eventbrite-locations", "GET", "/eventbrite/locations", Map.ofEntries(Map.entry("q", new Param("q", "query", false, "string", List.of(), "csv")), Map.entry("area", new Param("area", "query", false, "string", List.of(), "csv")), Map.entry("category", new Param("category", "query", false, "string", List.of("business", "science-and-tech", "music", "film-and-media", "arts", "fashion", "health", "sports-and-fitness", "travel-and-outdoor", "food-and-drink", "charity-and-causes", "government", "community", "spirituality", "family-and-education", "holiday", "home-and-lifestyle", "auto-boat-and-air", "hobbies", "school-activities", "other", "nightlife", "comedy", "sports", "seasonal", "science", "tech", "charity", "politics", "religion"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("page_size", new Param("page_size", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("eventbrite-organizer", new Operation("eventbrite-organizer", "GET", "/eventbrite/organizer", Map.ofEntries(Map.entry("organizer", new Param("organizer", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("eventbrite-organizer-events", new Operation("eventbrite-organizer-events", "GET", "/eventbrite/organizer-events", Map.ofEntries(Map.entry("organizer", new Param("organizer", "query", true, "string", List.of(), "csv")), Map.entry("scope", new Param("scope", "query", false, "string", List.of("upcoming", "past", "calendar"), "csv")), Map.entry("month", new Param("month", "query", false, "integer", List.of(), "csv")), Map.entry("year", new Param("year", "query", false, "integer", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("page_size", new Param("page_size", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("eventbrite-organizers", new Operation("eventbrite-organizers", "GET", "/eventbrite/organizers", Map.ofEntries(Map.entry("shard", new Param("shard", "query", false, "integer", List.of(), "csv")), Map.entry("q", new Param("q", "query", false, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("page_size", new Param("page_size", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("eventbrite-point-of-interest", new Operation("eventbrite-point-of-interest", "GET", "/eventbrite/point-of-interest", Map.ofEntries(Map.entry("poi", new Param("poi", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("eventbrite-points-of-interest", new Operation("eventbrite-points-of-interest", "GET", "/eventbrite/points-of-interest", Map.ofEntries(Map.entry("q", new Param("q", "query", false, "string", List.of(), "csv")), Map.entry("location", new Param("location", "query", false, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("page_size", new Param("page_size", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("eventbrite-search", new Operation("eventbrite-search", "GET", "/eventbrite/search", Map.ofEntries(Map.entry("location", new Param("location", "query", true, "string", List.of(), "csv")), Map.entry("category", new Param("category", "query", true, "string", List.of("business", "science-and-tech", "music", "film-and-media", "arts", "fashion", "health", "sports-and-fitness", "travel-and-outdoor", "food-and-drink", "charity-and-causes", "government", "community", "spirituality", "family-and-education", "holiday", "home-and-lifestyle", "auto-boat-and-air", "hobbies", "school-activities", "other", "nightlife", "comedy", "sports", "seasonal", "science", "tech", "charity", "politics", "religion"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("date", new Param("date", "query", false, "string", List.of("today", "tomorrow", "this_weekend", "this_week", "next_week", "this_month", "next_month"), "csv")), Map.entry("start_date", new Param("start_date", "query", false, "string", List.of(), "csv")), Map.entry("end_date", new Param("end_date", "query", false, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of("fr_BE", "fr_CA", "fr_CH"), "csv"))), List.of("application/json")));
        operations.put("eventbrite-things-to-do", new Operation("eventbrite-things-to-do", "GET", "/eventbrite/things-to-do", Map.ofEntries(Map.entry("location", new Param("location", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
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
        if (operation == null) throw new IllegalArgumentException("unknown Eventbrite operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (post) {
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
        if (post) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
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

    public Object collection(Map<String, ?> params) { return request("eventbrite-collection", params); }
    public Object event(Map<String, ?> params) { return request("eventbrite-event", params); }
    public Object locations(Map<String, ?> params) { return request("eventbrite-locations", params); }
    public Object organizer(Map<String, ?> params) { return request("eventbrite-organizer", params); }
    public Object organizerEvents(Map<String, ?> params) { return request("eventbrite-organizer-events", params); }
    public Object organizers(Map<String, ?> params) { return request("eventbrite-organizers", params); }
    public Object pointOfInterest(Map<String, ?> params) { return request("eventbrite-point-of-interest", params); }
    public Object pointsOfInterest(Map<String, ?> params) { return request("eventbrite-points-of-interest", params); }
    public Object search(Map<String, ?> params) { return request("eventbrite-search", params); }
    public Object thingsToDo(Map<String, ?> params) { return request("eventbrite-things-to-do", params); }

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
