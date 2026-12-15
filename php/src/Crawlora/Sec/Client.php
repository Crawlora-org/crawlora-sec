<?php

declare(strict_types=1);

namespace Crawlora\Sec;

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

    public const PLATFORM = 'sec';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 10;
    public const OPERATION_IDS = ["sec-company-intelligence", "sec-company-search", "sec-company-submissions", "sec-filing", "sec-filing-sections", "sec-financials", "sec-frames", "sec-full-text-search", "sec-insider", "sec-institutional-holdings"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"sec-company-intelligence": {"bodyParam": null, "bodyRequired": false, "id": "sec-company-intelligence", "method": "GET", "params": [{"description": "SEC CIK (numeric or zero-padded)", "in": "query", "name": "cik", "type": "string", "x-example": "320193"}, {"description": "Ticker symbol (alternative to cik)", "in": "query", "name": "ticker", "type": "string", "x-example": "AAPL"}, {"description": "Comma list of cross-source enrichments", "enum": ["market", "news", "hiring"], "in": "query", "name": "enrich", "type": "string"}, {"description": "ATS provider for hiring enrichment", "enum": ["greenhouse", "lever", "ashby", "workday", "smartrecruiters"], "in": "query", "name": "ats", "type": "string"}, {"description": "Careers board slug for hiring (greenhouse/lever/ashby/smartrecruiters)", "in": "query", "name": "careers_slug", "type": "string"}, {"description": "Workday tenant (hiring, when ats=workday)", "in": "query", "name": "tenant", "type": "string"}, {"description": "Workday datacenter shard (hiring, when ats=workday)", "in": "query", "name": "datacenter", "type": "string"}, {"description": "Workday career site (hiring, when ats=workday)", "in": "query", "name": "site", "type": "string"}], "path": "/sec/company/intelligence", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cik", "type": "string"}, {"in": "query", "name": "ticker", "type": "string"}, {"enum": ["market", "news", "hiring"], "in": "query", "name": "enrich", "type": "string"}, {"enum": ["greenhouse", "lever", "ashby", "workday", "smartrecruiters"], "in": "query", "name": "ats", "type": "string"}, {"in": "query", "name": "careers_slug", "type": "string"}, {"in": "query", "name": "tenant", "type": "string"}, {"in": "query", "name": "datacenter", "type": "string"}, {"in": "query", "name": "site", "type": "string"}], "security": ["ApiKeyAuth"]}, "sec-company-search": {"bodyParam": null, "bodyRequired": false, "id": "sec-company-search", "method": "GET", "params": [{"description": "Ticker symbol or company name", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "apple"}, {"description": "Max matches, default 10, max 100", "in": "query", "name": "limit", "type": "integer"}], "path": "/sec/company/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "sec-company-submissions": {"bodyParam": null, "bodyRequired": false, "id": "sec-company-submissions", "method": "GET", "params": [{"description": "SEC CIK (numeric or zero-padded)", "in": "query", "name": "cik", "type": "string", "x-example": "320193"}, {"description": "Ticker symbol (alternative to cik)", "in": "query", "name": "ticker", "type": "string", "x-example": "AAPL"}, {"description": "Filter by form type, e.g. 10-K, 10-Q, 8-K", "in": "query", "name": "form", "type": "string", "x-example": "10-K"}, {"description": "Earliest filing date (YYYY-MM-DD)", "in": "query", "name": "from", "type": "string"}, {"description": "Latest filing date (YYYY-MM-DD)", "in": "query", "name": "to", "type": "string"}, {"description": "Max filings, default 50, max 500", "in": "query", "name": "limit", "type": "integer"}], "path": "/sec/company/submissions", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cik", "type": "string"}, {"in": "query", "name": "ticker", "type": "string"}, {"in": "query", "name": "form", "type": "string"}, {"in": "query", "name": "from", "type": "string"}, {"in": "query", "name": "to", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "sec-filing": {"bodyParam": null, "bodyRequired": false, "id": "sec-filing", "method": "GET", "params": [{"description": "SEC CIK (numeric or zero-padded)", "in": "query", "name": "cik", "type": "string", "x-example": "320193"}, {"description": "Ticker symbol (alternative to cik)", "in": "query", "name": "ticker", "type": "string", "x-example": "AAPL"}, {"description": "Accession number", "in": "query", "name": "accession", "required": true, "type": "string", "x-example": "0000320193-25-000079"}], "path": "/sec/filing", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cik", "type": "string"}, {"in": "query", "name": "ticker", "type": "string"}, {"in": "query", "name": "accession", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "sec-filing-sections": {"bodyParam": null, "bodyRequired": false, "id": "sec-filing-sections", "method": "GET", "params": [{"description": "SEC CIK (numeric or zero-padded)", "in": "query", "name": "cik", "type": "string", "x-example": "320193"}, {"description": "Ticker symbol (alternative to cik)", "in": "query", "name": "ticker", "type": "string", "x-example": "AAPL"}, {"description": "Accession number", "in": "query", "name": "accession", "required": true, "type": "string", "x-example": "0000320193-25-000079"}, {"description": "Comma-separated item numbers to return, e.g. 1A,7", "in": "query", "name": "items", "type": "string", "x-example": "1A,7"}, {"description": "Max characters per section, default 20000, max 200000", "in": "query", "name": "max_chars", "type": "integer"}], "path": "/sec/filing/sections", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cik", "type": "string"}, {"in": "query", "name": "ticker", "type": "string"}, {"in": "query", "name": "accession", "required": true, "type": "string"}, {"in": "query", "name": "items", "type": "string"}, {"in": "query", "name": "max_chars", "type": "integer"}], "security": ["ApiKeyAuth"]}, "sec-financials": {"bodyParam": null, "bodyRequired": false, "id": "sec-financials", "method": "GET", "params": [{"description": "SEC CIK (numeric or zero-padded)", "in": "query", "name": "cik", "type": "string", "x-example": "320193"}, {"description": "Ticker symbol (alternative to cik)", "in": "query", "name": "ticker", "type": "string", "x-example": "AAPL"}, {"description": "Statement, default income", "enum": ["income", "balance", "cash_flow"], "in": "query", "name": "statement", "type": "string"}, {"description": "Period basis, default annual", "enum": ["annual", "quarterly"], "in": "query", "name": "period", "type": "string"}, {"description": "Number of periods, default 5, max 20", "in": "query", "name": "limit", "type": "integer"}], "path": "/sec/financials", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cik", "type": "string"}, {"in": "query", "name": "ticker", "type": "string"}, {"enum": ["income", "balance", "cash_flow"], "in": "query", "name": "statement", "type": "string"}, {"enum": ["annual", "quarterly"], "in": "query", "name": "period", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "sec-frames": {"bodyParam": null, "bodyRequired": false, "id": "sec-frames", "method": "GET", "params": [{"description": "XBRL concept tag, e.g. Assets, Revenues", "in": "query", "name": "concept", "required": true, "type": "string", "x-example": "Assets"}, {"description": "Reporting frame, e.g. CY2024, CY2024Q1, CY2024Q4I", "in": "query", "name": "period", "required": true, "type": "string", "x-example": "CY2024Q4I"}, {"description": "Unit of measure, default USD", "in": "query", "name": "unit", "type": "string", "x-example": "USD"}, {"description": "XBRL taxonomy, default us-gaap", "enum": ["dei", "ifrs-full", "srt", "us-gaap"], "in": "query", "name": "taxonomy", "type": "string"}, {"description": "Max companies, default 200, max 2000", "in": "query", "name": "limit", "type": "integer"}], "path": "/sec/frames", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "concept", "required": true, "type": "string"}, {"in": "query", "name": "period", "required": true, "type": "string"}, {"in": "query", "name": "unit", "type": "string"}, {"enum": ["dei", "ifrs-full", "srt", "us-gaap"], "in": "query", "name": "taxonomy", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "sec-full-text-search": {"bodyParam": null, "bodyRequired": false, "id": "sec-full-text-search", "method": "GET", "params": [{"description": "Search query (supports quoted phrases)", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "artificial intelligence"}, {"description": "Filter by form types, comma-separated", "in": "query", "name": "forms", "type": "string", "x-example": "10-K"}, {"description": "Earliest filing date (YYYY-MM-DD)", "in": "query", "name": "from", "type": "string"}, {"description": "Latest filing date (YYYY-MM-DD)", "in": "query", "name": "to", "type": "string"}, {"description": "1-based page number, default 1", "in": "query", "name": "page", "type": "integer"}], "path": "/sec/full-text-search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "forms", "type": "string"}, {"in": "query", "name": "from", "type": "string"}, {"in": "query", "name": "to", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "sec-insider": {"bodyParam": null, "bodyRequired": false, "id": "sec-insider", "method": "GET", "params": [{"description": "SEC CIK (numeric or zero-padded)", "in": "query", "name": "cik", "type": "string", "x-example": "320193"}, {"description": "Ticker symbol (alternative to cik)", "in": "query", "name": "ticker", "type": "string", "x-example": "AAPL"}, {"description": "Max transactions, default 10, max 30", "in": "query", "name": "limit", "type": "integer"}], "path": "/sec/insider", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cik", "type": "string"}, {"in": "query", "name": "ticker", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "sec-institutional-holdings": {"bodyParam": null, "bodyRequired": false, "id": "sec-institutional-holdings", "method": "GET", "params": [{"description": "Institutional manager CIK", "in": "query", "name": "cik", "required": true, "type": "string", "x-example": "1067983"}, {"description": "Max holdings, default 50, max 1000", "in": "query", "name": "limit", "type": "integer"}], "path": "/sec/institutional-holdings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cik", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}}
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
            'User-Agent: crawlora-sec-php/0.1.0',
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

    public function company_intelligence(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sec-company-intelligence", $params, $responseType);
    }
    public function company_search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sec-company-search", $params, $responseType);
    }
    public function company_submissions(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sec-company-submissions", $params, $responseType);
    }
    public function filing(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sec-filing", $params, $responseType);
    }
    public function filing_sections(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sec-filing-sections", $params, $responseType);
    }
    public function financials(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sec-financials", $params, $responseType);
    }
    public function frames(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sec-frames", $params, $responseType);
    }
    public function full_text_search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sec-full-text-search", $params, $responseType);
    }
    public function insider(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sec-insider", $params, $responseType);
    }
    public function institutional_holdings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sec-institutional-holdings", $params, $responseType);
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
