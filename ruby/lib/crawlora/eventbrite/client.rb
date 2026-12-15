require "json"
require "net/http"
require "uri"

module Crawlora
  module Eventbrite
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
      {"eventbrite-collection": {"bodyParam": null, "bodyRequired": false, "id": "eventbrite-collection", "method": "GET", "params": [{"description": "Collection page URL, {slug}-{id} segment or numeric collection id", "in": "query", "name": "collection", "required": true, "type": "string", "x-example": "4885058"}], "path": "/eventbrite/collection", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "collection", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "eventbrite-event": {"bodyParam": null, "bodyRequired": false, "id": "eventbrite-event", "method": "GET", "params": [{"description": "Numeric event id", "in": "query", "name": "event_id", "required": true, "type": "string", "x-example": "1999180911924"}], "path": "/eventbrite/event", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "event_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "eventbrite-locations": {"bodyParam": null, "bodyRequired": false, "id": "eventbrite-locations", "method": "GET", "params": [{"description": "Slug text filter, case-insensitive (spaces match hyphens)", "in": "query", "name": "q", "type": "string", "x-example": "new-york"}, {"description": "Area: the part of the slug before --, such as ny, ca, united-kingdom", "in": "query", "name": "area", "type": "string", "x-example": "ny"}, {"description": "Only locations with a browse page for this category", "enum": ["business", "science-and-tech", "music", "film-and-media", "arts", "fashion", "health", "sports-and-fitness", "travel-and-outdoor", "food-and-drink", "charity-and-causes", "government", "community", "spirituality", "family-and-education", "holiday", "home-and-lifestyle", "auto-boat-and-air", "hobbies", "school-activities", "other", "nightlife", "comedy", "sports", "seasonal", "science", "tech", "charity", "politics", "religion"], "in": "query", "name": "category", "type": "string"}, {"default": 1, "description": "Page, 1-based", "in": "query", "minimum": 1, "name": "page", "type": "integer"}, {"default": 100, "description": "Locations per page", "in": "query", "maximum": 500, "minimum": 1, "name": "page_size", "type": "integer"}], "path": "/eventbrite/locations", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "area", "type": "string"}, {"enum": ["business", "science-and-tech", "music", "film-and-media", "arts", "fashion", "health", "sports-and-fitness", "travel-and-outdoor", "food-and-drink", "charity-and-causes", "government", "community", "spirituality", "family-and-education", "holiday", "home-and-lifestyle", "auto-boat-and-air", "hobbies", "school-activities", "other", "nightlife", "comedy", "sports", "seasonal", "science", "tech", "charity", "politics", "religion"], "in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "eventbrite-organizer": {"bodyParam": null, "bodyRequired": false, "id": "eventbrite-organizer", "method": "GET", "params": [{"description": "Organizer profile URL, {slug}-{id} segment or numeric organizer id", "in": "query", "name": "organizer", "required": true, "type": "string", "x-example": "6154752783"}], "path": "/eventbrite/organizer", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "organizer", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "eventbrite-organizer-events": {"bodyParam": null, "bodyRequired": false, "id": "eventbrite-organizer-events", "method": "GET", "params": [{"description": "Organizer profile URL, {slug}-{id} segment or numeric organizer id", "in": "query", "name": "organizer", "required": true, "type": "string", "x-example": "13918197129"}, {"default": "upcoming", "description": "Which events to list", "enum": ["upcoming", "past", "calendar"], "in": "query", "name": "scope", "type": "string"}, {"description": "Month 1 to 12; required with scope calendar", "in": "query", "maximum": 12, "minimum": 1, "name": "month", "type": "integer", "x-example": 12}, {"description": "Year 2000 to 2100; required with scope calendar", "in": "query", "maximum": 2100, "minimum": 2000, "name": "year", "type": "integer", "x-example": 2026}, {"default": 1, "description": "Page, 1-based", "in": "query", "maximum": 1000, "minimum": 1, "name": "page", "type": "integer"}, {"default": 12, "description": "Events per page", "in": "query", "maximum": 50, "minimum": 1, "name": "page_size", "type": "integer"}], "path": "/eventbrite/organizer-events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "organizer", "required": true, "type": "string"}, {"enum": ["upcoming", "past", "calendar"], "in": "query", "name": "scope", "type": "string"}, {"in": "query", "name": "month", "type": "integer"}, {"in": "query", "name": "year", "type": "integer"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "eventbrite-organizers": {"bodyParam": null, "bodyRequired": false, "id": "eventbrite-organizers", "method": "GET", "params": [{"description": "Shard number to list; omit to list the shards", "in": "query", "maximum": 999, "minimum": 0, "name": "shard", "type": "integer", "x-example": 1}, {"description": "Slug text filter, case-insensitive; only with shard", "in": "query", "name": "q", "type": "string", "x-example": "coffee"}, {"default": 1, "description": "Page, 1-based; only with shard", "in": "query", "minimum": 1, "name": "page", "type": "integer"}, {"default": 100, "description": "Organizers per page; only with shard", "in": "query", "maximum": 500, "minimum": 1, "name": "page_size", "type": "integer"}], "path": "/eventbrite/organizers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "shard", "type": "integer"}, {"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "eventbrite-point-of-interest": {"bodyParam": null, "bodyRequired": false, "id": "eventbrite-point-of-interest", "method": "GET", "params": [{"description": "Point of interest page URL or {location}/{slug}--{id} path", "in": "query", "name": "poi", "required": true, "type": "string", "x-example": "united-kingdom--derbyshire/peak-district-national-park--wabZA"}], "path": "/eventbrite/point-of-interest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "poi", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "eventbrite-points-of-interest": {"bodyParam": null, "bodyRequired": false, "id": "eventbrite-points-of-interest", "method": "GET", "params": [{"description": "Slug text filter, case-insensitive (spaces match hyphens)", "in": "query", "name": "q", "type": "string", "x-example": "national-park"}, {"description": "Exact location slug", "in": "query", "name": "location", "type": "string", "x-example": "united-kingdom--derbyshire"}, {"default": 1, "description": "Page, 1-based", "in": "query", "minimum": 1, "name": "page", "type": "integer"}, {"default": 100, "description": "Places per page", "in": "query", "maximum": 500, "minimum": 1, "name": "page_size", "type": "integer"}], "path": "/eventbrite/points-of-interest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "location", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "eventbrite-search": {"bodyParam": null, "bodyRequired": false, "id": "eventbrite-search", "method": "GET", "params": [{"description": "Eventbrite location slug; list the valid slugs with eventbrite-locations", "in": "query", "name": "location", "required": true, "type": "string", "x-example": "ny--new-york"}, {"description": "Browse category", "enum": ["business", "science-and-tech", "music", "film-and-media", "arts", "fashion", "health", "sports-and-fitness", "travel-and-outdoor", "food-and-drink", "charity-and-causes", "government", "community", "spirituality", "family-and-education", "holiday", "home-and-lifestyle", "auto-boat-and-air", "hobbies", "school-activities", "other", "nightlife", "comedy", "sports", "seasonal", "science", "tech", "charity", "politics", "religion"], "in": "query", "name": "category", "required": true, "type": "string"}, {"default": 1, "description": "Page, 1-based", "in": "query", "maximum": 50, "minimum": 1, "name": "page", "type": "integer"}, {"description": "Date window relative to today", "enum": ["today", "tomorrow", "this_weekend", "this_week", "next_week", "this_month", "next_month"], "in": "query", "name": "date", "type": "string", "x-example": "this_weekend"}, {"description": "Start of a custom window, YYYY-MM-DD; needs end_date and cannot be combined with date", "in": "query", "name": "start_date", "type": "string", "x-example": "2026-12-10"}, {"description": "End of a custom window, YYYY-MM-DD; needs start_date", "in": "query", "name": "end_date", "type": "string", "x-example": "2026-12-12"}, {"description": "Interface locale served under a path prefix", "enum": ["fr_BE", "fr_CA", "fr_CH"], "in": "query", "name": "locale", "type": "string"}], "path": "/eventbrite/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "location", "required": true, "type": "string"}, {"enum": ["business", "science-and-tech", "music", "film-and-media", "arts", "fashion", "health", "sports-and-fitness", "travel-and-outdoor", "food-and-drink", "charity-and-causes", "government", "community", "spirituality", "family-and-education", "holiday", "home-and-lifestyle", "auto-boat-and-air", "hobbies", "school-activities", "other", "nightlife", "comedy", "sports", "seasonal", "science", "tech", "charity", "politics", "religion"], "in": "query", "name": "category", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["today", "tomorrow", "this_weekend", "this_week", "next_week", "this_month", "next_month"], "in": "query", "name": "date", "type": "string"}, {"in": "query", "name": "start_date", "type": "string"}, {"in": "query", "name": "end_date", "type": "string"}, {"enum": ["fr_BE", "fr_CA", "fr_CH"], "in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "eventbrite-things-to-do": {"bodyParam": null, "bodyRequired": false, "id": "eventbrite-things-to-do", "method": "GET", "params": [{"description": "Eventbrite location slug; list the valid slugs with eventbrite-locations", "in": "query", "name": "location", "required": true, "type": "string", "x-example": "ny--new-york"}], "path": "/eventbrite/things-to-do", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "location", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["eventbrite-collection", "eventbrite-event", "eventbrite-locations", "eventbrite-organizer", "eventbrite-organizer-events", "eventbrite-organizers", "eventbrite-point-of-interest", "eventbrite-points-of-interest", "eventbrite-search", "eventbrite-things-to-do"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-eventbrite-ruby/0.1.0", transport: nil)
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

            define_method('collection') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('eventbrite-collection', params, response_type: response_type)
      end
      define_method('event') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('eventbrite-event', params, response_type: response_type)
      end
      define_method('locations') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('eventbrite-locations', params, response_type: response_type)
      end
      define_method('organizer') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('eventbrite-organizer', params, response_type: response_type)
      end
      define_method('organizer_events') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('eventbrite-organizer-events', params, response_type: response_type)
      end
      define_method('organizers') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('eventbrite-organizers', params, response_type: response_type)
      end
      define_method('point_of_interest') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('eventbrite-point-of-interest', params, response_type: response_type)
      end
      define_method('points_of_interest') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('eventbrite-points-of-interest', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('eventbrite-search', params, response_type: response_type)
      end
      define_method('things_to_do') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('eventbrite-things-to-do', params, response_type: response_type)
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
