## ADDED Requirements

### Requirement: The list can be filtered by store
When repos are held by more than one store, the Chat Log SHALL offer a Store filter above the Repo filter, with all stores or one. A chosen store SHALL narrow the conversations, the Repo choices and the Change choices to the repos that store holds. With one store, the filter SHALL NOT be shown.

#### Scenario: Choosing a store narrows the list
- **WHEN** the user picks a store
- **THEN** only conversations of that store's repos are listed, and only those repos and their changes are offered

#### Scenario: A repo of another store is cleared
- **WHEN** a repo is chosen and the user then picks a store that does not hold it
- **THEN** the repo choice returns to All

#### Scenario: One store
- **WHEN** every repo is held by one store
- **THEN** no Store filter is shown and the page behaves as before

#### Scenario: Nothing recorded in the store
- **WHEN** a store is chosen and none of its repos has a conversation
- **THEN** the page says nothing matches the filters, not that nothing was ever recorded
