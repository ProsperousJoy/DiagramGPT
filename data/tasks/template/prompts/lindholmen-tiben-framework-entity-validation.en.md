Draw the following UML diagram in UML XMI. It has 6 elements and 3 relationships.
Title: Entity validation

Elements:
E1. Class "ValidationResult"
E2. Class "EntityValidator"
E3. Operation "validate" (inside E2)
E4. Class "EntityValidationResult"
E5. Operation "EntityValidationResult" (inside E4)
E6. Class "ValidatorsRegistry"

Relationships:
R1. Association from E4 to E1 "entityValidationResult_validationResult_1"
R2. Dependency from E2 to E4 "store validation results into"
R3. Dependency from E2 to E6 "retrieve validator used for validation using"
