# spl-py/rag-stores Specification

## Purpose

Defines where the SPL recipe and Code-RAG stores live, how their locations are resolved and overridden, how splc and text2spl use them, and how missing or empty stores are reported.

## Requirements

### Requirement: Stores live under the user's SPL home by default
The recipe store and the Code-RAG store SHALL default to locations under `~/.spl/rag/`, independent of the current working directory.

#### Scenario: Default locations
- **WHEN** no override is configured
- **THEN** the recipe store is `~/.spl/rag/recipes` and the Code-RAG store is `~/.spl/rag/code`

#### Scenario: Working directory does not matter
- **WHEN** the same command is run from two different directories
- **THEN** both runs use the same store

### Requirement: Store locations can be overridden
The base directory SHALL be overridable by the `SPL_RAG_HOME` environment variable, and the Code-RAG location by the existing `code_rag.storage_dir` config key and the `--storage-dir` option, with precedence option, then config, then environment, then default.

#### Scenario: Environment override
- **WHEN** `SPL_RAG_HOME` is set to a directory
- **THEN** both stores are created and read under that directory

#### Scenario: Explicit option wins
- **WHEN** `--storage-dir` is passed to a `code-rag` command
- **THEN** that directory is used regardless of config or environment

### Requirement: The recipe index is built from this repository's catalog
The recipe indexer SHALL read the recipe catalog and sources from this repository by default, not from a sibling checkout, and SHALL accept an explicit catalog path.

#### Scenario: Default indexing
- **WHEN** the indexer is run with no arguments in a checkout of this repository
- **THEN** it indexes the recipes listed in this repository's `cookbook/cookbook_catalog.json`

### Requirement: splc retrieves few-shot examples from the recipe store
When `--rag` is on, `splc` SHALL retrieve up to `--rag-k` similar recipes from the recipe store and include them as few-shot context.

#### Scenario: Store present
- **WHEN** the recipe store has been indexed and `splc` runs with `--rag`
- **THEN** the prompt context contains the retrieved recipes

### Requirement: Missing or empty stores are reported, not hidden
If a RAG store is missing, empty, or cannot be loaded, the command SHALL say so on its normal output, name the store path, and name the command that builds it. `splc` SHALL continue without few-shot context; `text2spl` SHALL continue with its built-in static examples.

#### Scenario: splc with no recipe store
- **WHEN** `splc --rag` runs and the recipe store does not exist
- **THEN** a warning naming the path and the indexing command is shown without needing `--verbose`, and compilation continues

#### Scenario: text2spl with an empty Code-RAG store
- **WHEN** `text2spl` runs with Code-RAG enabled and the store has no entries
- **THEN** it uses the static examples and tells the user how to seed the store

### Requirement: text2spl uses retrieved examples when the store has entries
When Code-RAG is enabled and the store is non-empty, `text2spl` SHALL include the retrieved description/SPL pairs in its prompt in place of the static examples.

#### Scenario: Seeded store
- **WHEN** the Code-RAG store contains pairs and a description is compiled
- **THEN** the compile prompt contains the top-k most similar stored pairs
