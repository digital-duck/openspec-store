# graflang/kernel-stdin Specification

## Purpose

A kernel node runs without a person at a terminal, so reading from the terminal must fail at once and in a way a recipe can handle.

## Requirements

### Requirement: input() in a kernel node fails at once
When the code of a kernel (`backend: kernel` or `jupyter:<kernel>`) node calls `input()`, the call SHALL raise `EOFError` immediately, as a closed stdin does for a `subprocess` node, and SHALL NOT wait for the node's timeout.

#### Scenario: A recipe catches the end of input
- **WHEN** a kernel node's code calls `input()` inside `try ... except EOFError`
- **THEN** its except branch runs and the node completes in well under its timeout
