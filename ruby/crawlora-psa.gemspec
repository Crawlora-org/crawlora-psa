require_relative "lib/crawlora/psa/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-psa"
  spec.version = Crawlora::Psa::VERSION
  spec.summary = "PSA API client for Crawlora (24 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted PSA API. Access certification, population reports, card prices, checklists, autographs, bats, and tickets. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=psa-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-psa", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-psa/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
