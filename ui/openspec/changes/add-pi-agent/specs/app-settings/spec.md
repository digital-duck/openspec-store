## ADDED Requirements

### Requirement: The developer chooses Pi's model
The Settings page SHALL offer the models Pi can use with the keys and sign-ins its turns get, and those added under `pi_models:` in the settings file, separately from Claude's models. The choice SHALL be kept when another agent is selected. Left at its default, Pi's own setting applies.

#### Scenario: Choose a model
- **WHEN** the user selects Pi, picks a model and sends a message
- **THEN** the turn uses that model

#### Scenario: Switch back
- **WHEN** the user selects Claude again
- **THEN** the Claude model chosen before is used and the Pi choice is kept

#### Scenario: No usable model
- **WHEN** Pi has no model it can use
- **THEN** the page says how to sign in or configure one

#### Scenario: Effort
- **WHEN** an effort level is chosen and Pi is selected
- **THEN** it is passed to Pi as its thinking level
