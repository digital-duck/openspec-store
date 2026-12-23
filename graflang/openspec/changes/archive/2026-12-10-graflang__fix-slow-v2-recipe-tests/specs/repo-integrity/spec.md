# Spec Delta

## ADDED Requirements

### Requirement: Offline suite makes no live network calls
Tests in the default mode SHALL NOT call a live web search or model API, and SHALL NOT wait on a recipe's real sleep or terminal input.

#### Scenario: Recipes with web search
- **WHEN** the v2 recipe comparison runs a recipe that uses `web_search`
- **THEN** the tool gets canned results from the test stub, and the recipe finishes in seconds
