require_relative "lib/crawlora/eventbrite/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-eventbrite"
  spec.version = Crawlora::Eventbrite::VERSION
  spec.summary = "Eventbrite API client for Crawlora (10 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Eventbrite API. Access event search, collections, organizers, locations, and local things to do. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=eventbrite-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-eventbrite", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-eventbrite/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
