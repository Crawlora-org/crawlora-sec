require_relative "lib/crawlora/sec/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-sec"
  spec.version = Crawlora::Sec::VERSION
  spec.summary = "SEC EDGAR API client for Crawlora (10 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted SEC EDGAR API. Access public filings, company submissions, financial statements, insider transactions, and institutional holdings. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=sec-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-sec", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-sec/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
