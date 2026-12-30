## MODIFIED Requirements

### Requirement: Sign out
The app SHALL let the signed-in user sign out with a control labelled Logoff, which removes the stored token, and SHALL show the signed-in user's email above it.

#### Scenario: Sign out
- **WHEN** the user chooses Logoff
- **THEN** the stored token is removed and the sign-in screen is shown

#### Scenario: Who is signed in
- **WHEN** a tab screen is shown after sign-in or after a stored session is restored
- **THEN** the signed-in user's email is shown above Logoff, and when it cannot be loaded nothing is shown in its place
