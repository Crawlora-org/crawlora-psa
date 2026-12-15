require "json"
require "net/http"
require "uri"

module Crawlora
  module Psa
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
      {"psa-autographfacts-categories": {"bodyParam": null, "bodyRequired": false, "id": "psa-autographfacts-categories", "method": "GET", "params": [], "path": "/psa/autographfacts/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "psa-autographfacts-gallery": {"bodyParam": null, "bodyRequired": false, "id": "psa-autographfacts-gallery", "method": "GET", "params": [{"description": "Numeric subject id, from a psa-autographfacts-subjects result", "in": "query", "name": "subject_id", "required": true, "type": "string", "x-example": "1"}], "path": "/psa/autographfacts/gallery", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "subject_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "psa-autographfacts-subject": {"bodyParam": null, "bodyRequired": false, "id": "psa-autographfacts-subject", "method": "GET", "params": [{"description": "Numeric subject id, from a psa-autographfacts-subjects result", "in": "query", "name": "subject_id", "required": true, "type": "string", "x-example": "1"}], "path": "/psa/autographfacts/subject", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "subject_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "psa-autographfacts-subjects": {"bodyParam": null, "bodyRequired": false, "id": "psa-autographfacts-subjects", "method": "GET", "params": [{"description": "Category id, from psa-autographfacts-categories", "in": "query", "name": "category_id", "required": true, "type": "integer", "x-example": 4}], "path": "/psa/autographfacts/subjects", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category_id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "psa-cardfacts-card": {"bodyParam": null, "bodyRequired": false, "id": "psa-cardfacts-card", "method": "GET", "params": [{"description": "Numeric CardFacts card id, e.g. 48881", "in": "query", "name": "card_id", "required": true, "type": "string", "x-example": "48881"}], "path": "/psa/cardfacts/card", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "card_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "psa-cardfacts-categories": {"bodyParam": null, "bodyRequired": false, "id": "psa-cardfacts-categories", "method": "GET", "params": [], "path": "/psa/cardfacts/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "psa-cardfacts-checklist": {"bodyParam": null, "bodyRequired": false, "id": "psa-cardfacts-checklist", "method": "GET", "params": [{"description": "Numeric set id, from a psa-cardfacts-sets result", "in": "query", "name": "set_id", "required": true, "type": "string", "x-example": "34071"}], "path": "/psa/cardfacts/checklist", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "set_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "psa-cardfacts-population": {"bodyParam": null, "bodyRequired": false, "id": "psa-cardfacts-population", "method": "GET", "params": [{"description": "Numeric CardFacts card id, e.g. 48881", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "48881"}], "path": "/psa/cardfacts/population", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "psa-cardfacts-sets": {"bodyParam": null, "bodyRequired": false, "id": "psa-cardfacts-sets", "method": "GET", "params": [{"description": "Category id, from psa-cardfacts-categories", "in": "query", "name": "category_id", "required": true, "type": "integer", "x-example": 13}], "path": "/psa/cardfacts/sets", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category_id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "psa-cert-lookup": {"bodyParam": null, "bodyRequired": false, "id": "psa-cert-lookup", "method": "GET", "params": [{"description": "PSA certification number, numeric, e.g. \\", "in": "query", "name": "cert_number", "required": true, "type": "string", "x-example": "125866845"}], "path": "/psa/cert-lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cert_number", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "psa-price-guide-categories": {"bodyParam": null, "bodyRequired": false, "id": "psa-price-guide-categories", "method": "GET", "params": [], "path": "/psa/price-guide/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "psa-price-guide-search": {"bodyParam": null, "bodyRequired": false, "id": "psa-price-guide-search", "method": "GET", "params": [{"description": "Free-text search term, e.g. a player/subject name or set name", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "griffey"}, {"description": "One-based result page, default 1", "in": "query", "name": "page", "type": "integer"}, {"description": "Results per page, default 50, max 100", "in": "query", "name": "page_size", "type": "integer"}], "path": "/psa/price-guide/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "psa-price-guide-set": {"bodyParam": null, "bodyRequired": false, "id": "psa-price-guide-set", "method": "GET", "params": [{"description": "Category URL path segment, from psa-price-guide-categories or a psa-price-guide-search result", "in": "query", "name": "category_path", "required": true, "type": "string", "x-example": "baseball-card-values"}, {"description": "Set URL path segment, from a psa-price-guide-search result", "in": "query", "name": "set_path", "required": true, "type": "string", "x-example": "1974-topps"}, {"description": "PSA's own numeric set id, from a psa-price-guide-search result", "in": "query", "name": "set_id", "required": true, "type": "string", "x-example": "1239"}], "path": "/psa/price-guide/set", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category_path", "required": true, "type": "string"}, {"in": "query", "name": "set_path", "required": true, "type": "string"}, {"in": "query", "name": "set_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "psa-price-guide-sets": {"bodyParam": null, "bodyRequired": false, "id": "psa-price-guide-sets", "method": "GET", "params": [{"description": "Set-name search term, e.g. 1974 topps", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "1974 topps"}, {"description": "Restrict to one category. Allowed values: baseball-card-values, basketball-card-values, boxing-card-values, football-card-values, golf-card-values, hockey-card-values, soccer-card-values, non-sports-tcg-card-values, racing-card-values, sports-ticket-values, tennis-card-values, unopened-pack-values, presidential-autograph-values, sports-autograph-values, game-used-bat-values, graded-baseball-values. Default: every category.", "enum": ["baseball-card-values", "basketball-card-values", "boxing-card-values", "football-card-values", "golf-card-values", "hockey-card-values", "soccer-card-values", "non-sports-tcg-card-values", "racing-card-values", "sports-ticket-values", "tennis-card-values", "unopened-pack-values", "presidential-autograph-values", "sports-autograph-values", "game-used-bat-values", "graded-baseball-values"], "in": "query", "name": "category_path", "type": "string"}, {"description": "One-based result page, default 1", "in": "query", "name": "page", "type": "integer"}, {"description": "Sets per page, default 50, max 100", "in": "query", "name": "page_size", "type": "integer"}], "path": "/psa/price-guide/sets", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"enum": ["baseball-card-values", "basketball-card-values", "boxing-card-values", "football-card-values", "golf-card-values", "hockey-card-values", "soccer-card-values", "non-sports-tcg-card-values", "racing-card-values", "sports-ticket-values", "tennis-card-values", "unopened-pack-values", "presidential-autograph-values", "sports-autograph-values", "game-used-bat-values", "graded-baseball-values"], "in": "query", "name": "category_path", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "psa-probatfacts-categories": {"bodyParam": null, "bodyRequired": false, "id": "psa-probatfacts-categories", "method": "GET", "params": [], "path": "/psa/probatfacts/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "psa-probatfacts-gallery": {"bodyParam": null, "bodyRequired": false, "id": "psa-probatfacts-gallery", "method": "GET", "params": [{"description": "Numeric subject id, from a psa-probatfacts-subjects result", "in": "query", "name": "subject_id", "required": true, "type": "string", "x-example": "1490"}], "path": "/psa/probatfacts/gallery", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "subject_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "psa-probatfacts-subject": {"bodyParam": null, "bodyRequired": false, "id": "psa-probatfacts-subject", "method": "GET", "params": [{"description": "Numeric subject id, from a psa-probatfacts-subjects result", "in": "query", "name": "subject_id", "required": true, "type": "string", "x-example": "1490"}], "path": "/psa/probatfacts/subject", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "subject_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "psa-probatfacts-subjects": {"bodyParam": null, "bodyRequired": false, "id": "psa-probatfacts-subjects", "method": "GET", "params": [{"description": "Category id, from psa-probatfacts-categories", "in": "query", "name": "category_id", "required": true, "type": "integer", "x-example": 29}], "path": "/psa/probatfacts/subjects", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category_id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "psa-ticketfacts-categories": {"bodyParam": null, "bodyRequired": false, "id": "psa-ticketfacts-categories", "method": "GET", "params": [], "path": "/psa/ticketfacts/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "psa-ticketfacts-gallery": {"bodyParam": null, "bodyRequired": false, "id": "psa-ticketfacts-gallery", "method": "GET", "params": [{"description": "Numeric subject id, from a psa-ticketfacts-subjects result", "in": "query", "name": "subject_id", "required": true, "type": "string", "x-example": "1147"}], "path": "/psa/ticketfacts/gallery", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "subject_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "psa-ticketfacts-population": {"bodyParam": null, "bodyRequired": false, "id": "psa-ticketfacts-population", "method": "GET", "params": [{"description": "Numeric TicketFacts event id, e.g. 1147 (Super Bowl I)", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "1147"}], "path": "/psa/ticketfacts/population", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "psa-ticketfacts-prices": {"bodyParam": null, "bodyRequired": false, "id": "psa-ticketfacts-prices", "method": "GET", "params": [{"description": "Numeric TicketFacts event id, e.g. 1147 (Super Bowl I)", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "1147"}], "path": "/psa/ticketfacts/prices", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "psa-ticketfacts-subject": {"bodyParam": null, "bodyRequired": false, "id": "psa-ticketfacts-subject", "method": "GET", "params": [{"description": "Numeric subject id, from a psa-ticketfacts-subjects result", "in": "query", "name": "subject_id", "required": true, "type": "string", "x-example": "1147"}], "path": "/psa/ticketfacts/subject", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "subject_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "psa-ticketfacts-subjects": {"bodyParam": null, "bodyRequired": false, "id": "psa-ticketfacts-subjects", "method": "GET", "params": [{"description": "Category id, from psa-ticketfacts-categories", "in": "query", "name": "category_id", "required": true, "type": "integer", "x-example": 21}], "path": "/psa/ticketfacts/subjects", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category_id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["psa-autographfacts-categories", "psa-autographfacts-gallery", "psa-autographfacts-subject", "psa-autographfacts-subjects", "psa-cardfacts-card", "psa-cardfacts-categories", "psa-cardfacts-checklist", "psa-cardfacts-population", "psa-cardfacts-sets", "psa-cert-lookup", "psa-price-guide-categories", "psa-price-guide-search", "psa-price-guide-set", "psa-price-guide-sets", "psa-probatfacts-categories", "psa-probatfacts-gallery", "psa-probatfacts-subject", "psa-probatfacts-subjects", "psa-ticketfacts-categories", "psa-ticketfacts-gallery", "psa-ticketfacts-population", "psa-ticketfacts-prices", "psa-ticketfacts-subject", "psa-ticketfacts-subjects"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-psa-ruby/0.1.0", transport: nil)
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

            define_method('autographfacts_categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('psa-autographfacts-categories', params, response_type: response_type)
      end
      define_method('autographfacts_gallery') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('psa-autographfacts-gallery', params, response_type: response_type)
      end
      define_method('autographfacts_subject') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('psa-autographfacts-subject', params, response_type: response_type)
      end
      define_method('autographfacts_subjects') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('psa-autographfacts-subjects', params, response_type: response_type)
      end
      define_method('cardfacts_card') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('psa-cardfacts-card', params, response_type: response_type)
      end
      define_method('cardfacts_categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('psa-cardfacts-categories', params, response_type: response_type)
      end
      define_method('cardfacts_checklist') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('psa-cardfacts-checklist', params, response_type: response_type)
      end
      define_method('cardfacts_population') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('psa-cardfacts-population', params, response_type: response_type)
      end
      define_method('cardfacts_sets') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('psa-cardfacts-sets', params, response_type: response_type)
      end
      define_method('cert_lookup') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('psa-cert-lookup', params, response_type: response_type)
      end
      define_method('price_guide_categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('psa-price-guide-categories', params, response_type: response_type)
      end
      define_method('price_guide_search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('psa-price-guide-search', params, response_type: response_type)
      end
      define_method('price_guide_set') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('psa-price-guide-set', params, response_type: response_type)
      end
      define_method('price_guide_sets') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('psa-price-guide-sets', params, response_type: response_type)
      end
      define_method('probatfacts_categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('psa-probatfacts-categories', params, response_type: response_type)
      end
      define_method('probatfacts_gallery') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('psa-probatfacts-gallery', params, response_type: response_type)
      end
      define_method('probatfacts_subject') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('psa-probatfacts-subject', params, response_type: response_type)
      end
      define_method('probatfacts_subjects') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('psa-probatfacts-subjects', params, response_type: response_type)
      end
      define_method('ticketfacts_categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('psa-ticketfacts-categories', params, response_type: response_type)
      end
      define_method('ticketfacts_gallery') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('psa-ticketfacts-gallery', params, response_type: response_type)
      end
      define_method('ticketfacts_population') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('psa-ticketfacts-population', params, response_type: response_type)
      end
      define_method('ticketfacts_prices') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('psa-ticketfacts-prices', params, response_type: response_type)
      end
      define_method('ticketfacts_subject') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('psa-ticketfacts-subject', params, response_type: response_type)
      end
      define_method('ticketfacts_subjects') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('psa-ticketfacts-subjects', params, response_type: response_type)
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
