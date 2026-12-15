require "json"
require "net/http"
require "uri"

module Crawlora
  module Sec
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"sec-company-intelligence": {"bodyParam": null, "bodyRequired": false, "id": "sec-company-intelligence", "method": "GET", "params": [{"description": "SEC CIK (numeric or zero-padded)", "in": "query", "name": "cik", "type": "string", "x-example": "320193"}, {"description": "Ticker symbol (alternative to cik)", "in": "query", "name": "ticker", "type": "string", "x-example": "AAPL"}, {"description": "Comma list of cross-source enrichments", "enum": ["market", "news", "hiring"], "in": "query", "name": "enrich", "type": "string"}, {"description": "ATS provider for hiring enrichment", "enum": ["greenhouse", "lever", "ashby", "workday", "smartrecruiters"], "in": "query", "name": "ats", "type": "string"}, {"description": "Careers board slug for hiring (greenhouse/lever/ashby/smartrecruiters)", "in": "query", "name": "careers_slug", "type": "string"}, {"description": "Workday tenant (hiring, when ats=workday)", "in": "query", "name": "tenant", "type": "string"}, {"description": "Workday datacenter shard (hiring, when ats=workday)", "in": "query", "name": "datacenter", "type": "string"}, {"description": "Workday career site (hiring, when ats=workday)", "in": "query", "name": "site", "type": "string"}], "path": "/sec/company/intelligence", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cik", "type": "string"}, {"in": "query", "name": "ticker", "type": "string"}, {"enum": ["market", "news", "hiring"], "in": "query", "name": "enrich", "type": "string"}, {"enum": ["greenhouse", "lever", "ashby", "workday", "smartrecruiters"], "in": "query", "name": "ats", "type": "string"}, {"in": "query", "name": "careers_slug", "type": "string"}, {"in": "query", "name": "tenant", "type": "string"}, {"in": "query", "name": "datacenter", "type": "string"}, {"in": "query", "name": "site", "type": "string"}], "security": ["ApiKeyAuth"]}, "sec-company-search": {"bodyParam": null, "bodyRequired": false, "id": "sec-company-search", "method": "GET", "params": [{"description": "Ticker symbol or company name", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "apple"}, {"description": "Max matches, default 10, max 100", "in": "query", "name": "limit", "type": "integer"}], "path": "/sec/company/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "sec-company-submissions": {"bodyParam": null, "bodyRequired": false, "id": "sec-company-submissions", "method": "GET", "params": [{"description": "SEC CIK (numeric or zero-padded)", "in": "query", "name": "cik", "type": "string", "x-example": "320193"}, {"description": "Ticker symbol (alternative to cik)", "in": "query", "name": "ticker", "type": "string", "x-example": "AAPL"}, {"description": "Filter by form type, e.g. 10-K, 10-Q, 8-K", "in": "query", "name": "form", "type": "string", "x-example": "10-K"}, {"description": "Earliest filing date (YYYY-MM-DD)", "in": "query", "name": "from", "type": "string"}, {"description": "Latest filing date (YYYY-MM-DD)", "in": "query", "name": "to", "type": "string"}, {"description": "Max filings, default 50, max 500", "in": "query", "name": "limit", "type": "integer"}], "path": "/sec/company/submissions", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cik", "type": "string"}, {"in": "query", "name": "ticker", "type": "string"}, {"in": "query", "name": "form", "type": "string"}, {"in": "query", "name": "from", "type": "string"}, {"in": "query", "name": "to", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "sec-filing": {"bodyParam": null, "bodyRequired": false, "id": "sec-filing", "method": "GET", "params": [{"description": "SEC CIK (numeric or zero-padded)", "in": "query", "name": "cik", "type": "string", "x-example": "320193"}, {"description": "Ticker symbol (alternative to cik)", "in": "query", "name": "ticker", "type": "string", "x-example": "AAPL"}, {"description": "Accession number", "in": "query", "name": "accession", "required": true, "type": "string", "x-example": "0000320193-25-000079"}], "path": "/sec/filing", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cik", "type": "string"}, {"in": "query", "name": "ticker", "type": "string"}, {"in": "query", "name": "accession", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "sec-filing-sections": {"bodyParam": null, "bodyRequired": false, "id": "sec-filing-sections", "method": "GET", "params": [{"description": "SEC CIK (numeric or zero-padded)", "in": "query", "name": "cik", "type": "string", "x-example": "320193"}, {"description": "Ticker symbol (alternative to cik)", "in": "query", "name": "ticker", "type": "string", "x-example": "AAPL"}, {"description": "Accession number", "in": "query", "name": "accession", "required": true, "type": "string", "x-example": "0000320193-25-000079"}, {"description": "Comma-separated item numbers to return, e.g. 1A,7", "in": "query", "name": "items", "type": "string", "x-example": "1A,7"}, {"description": "Max characters per section, default 20000, max 200000", "in": "query", "name": "max_chars", "type": "integer"}], "path": "/sec/filing/sections", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cik", "type": "string"}, {"in": "query", "name": "ticker", "type": "string"}, {"in": "query", "name": "accession", "required": true, "type": "string"}, {"in": "query", "name": "items", "type": "string"}, {"in": "query", "name": "max_chars", "type": "integer"}], "security": ["ApiKeyAuth"]}, "sec-financials": {"bodyParam": null, "bodyRequired": false, "id": "sec-financials", "method": "GET", "params": [{"description": "SEC CIK (numeric or zero-padded)", "in": "query", "name": "cik", "type": "string", "x-example": "320193"}, {"description": "Ticker symbol (alternative to cik)", "in": "query", "name": "ticker", "type": "string", "x-example": "AAPL"}, {"description": "Statement, default income", "enum": ["income", "balance", "cash_flow"], "in": "query", "name": "statement", "type": "string"}, {"description": "Period basis, default annual", "enum": ["annual", "quarterly"], "in": "query", "name": "period", "type": "string"}, {"description": "Number of periods, default 5, max 20", "in": "query", "name": "limit", "type": "integer"}], "path": "/sec/financials", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cik", "type": "string"}, {"in": "query", "name": "ticker", "type": "string"}, {"enum": ["income", "balance", "cash_flow"], "in": "query", "name": "statement", "type": "string"}, {"enum": ["annual", "quarterly"], "in": "query", "name": "period", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "sec-frames": {"bodyParam": null, "bodyRequired": false, "id": "sec-frames", "method": "GET", "params": [{"description": "XBRL concept tag, e.g. Assets, Revenues", "in": "query", "name": "concept", "required": true, "type": "string", "x-example": "Assets"}, {"description": "Reporting frame, e.g. CY2024, CY2024Q1, CY2024Q4I", "in": "query", "name": "period", "required": true, "type": "string", "x-example": "CY2024Q4I"}, {"description": "Unit of measure, default USD", "in": "query", "name": "unit", "type": "string", "x-example": "USD"}, {"description": "XBRL taxonomy, default us-gaap", "enum": ["dei", "ifrs-full", "srt", "us-gaap"], "in": "query", "name": "taxonomy", "type": "string"}, {"description": "Max companies, default 200, max 2000", "in": "query", "name": "limit", "type": "integer"}], "path": "/sec/frames", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "concept", "required": true, "type": "string"}, {"in": "query", "name": "period", "required": true, "type": "string"}, {"in": "query", "name": "unit", "type": "string"}, {"enum": ["dei", "ifrs-full", "srt", "us-gaap"], "in": "query", "name": "taxonomy", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "sec-full-text-search": {"bodyParam": null, "bodyRequired": false, "id": "sec-full-text-search", "method": "GET", "params": [{"description": "Search query (supports quoted phrases)", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "artificial intelligence"}, {"description": "Filter by form types, comma-separated", "in": "query", "name": "forms", "type": "string", "x-example": "10-K"}, {"description": "Earliest filing date (YYYY-MM-DD)", "in": "query", "name": "from", "type": "string"}, {"description": "Latest filing date (YYYY-MM-DD)", "in": "query", "name": "to", "type": "string"}, {"description": "1-based page number, default 1", "in": "query", "name": "page", "type": "integer"}], "path": "/sec/full-text-search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "forms", "type": "string"}, {"in": "query", "name": "from", "type": "string"}, {"in": "query", "name": "to", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "sec-insider": {"bodyParam": null, "bodyRequired": false, "id": "sec-insider", "method": "GET", "params": [{"description": "SEC CIK (numeric or zero-padded)", "in": "query", "name": "cik", "type": "string", "x-example": "320193"}, {"description": "Ticker symbol (alternative to cik)", "in": "query", "name": "ticker", "type": "string", "x-example": "AAPL"}, {"description": "Max transactions, default 10, max 30", "in": "query", "name": "limit", "type": "integer"}], "path": "/sec/insider", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cik", "type": "string"}, {"in": "query", "name": "ticker", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "sec-institutional-holdings": {"bodyParam": null, "bodyRequired": false, "id": "sec-institutional-holdings", "method": "GET", "params": [{"description": "Institutional manager CIK", "in": "query", "name": "cik", "required": true, "type": "string", "x-example": "1067983"}, {"description": "Max holdings, default 50, max 1000", "in": "query", "name": "limit", "type": "integer"}], "path": "/sec/institutional-holdings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cik", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["sec-company-intelligence", "sec-company-search", "sec-company-submissions", "sec-filing", "sec-filing-sections", "sec-financials", "sec-frames", "sec-full-text-search", "sec-insider", "sec-institutional-holdings"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-sec-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('company_intelligence') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('sec-company-intelligence', params, response_type: response_type)
      end
      define_method('company_search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('sec-company-search', params, response_type: response_type)
      end
      define_method('company_submissions') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('sec-company-submissions', params, response_type: response_type)
      end
      define_method('filing') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('sec-filing', params, response_type: response_type)
      end
      define_method('filing_sections') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('sec-filing-sections', params, response_type: response_type)
      end
      define_method('financials') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('sec-financials', params, response_type: response_type)
      end
      define_method('frames') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('sec-frames', params, response_type: response_type)
      end
      define_method('full_text_search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('sec-full-text-search', params, response_type: response_type)
      end
      define_method('insider') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('sec-insider', params, response_type: response_type)
      end
      define_method('institutional_holdings') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('sec-institutional-holdings', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
