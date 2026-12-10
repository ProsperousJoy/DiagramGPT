Draw the following UML diagram in UML XMI. It has 16 elements and 5 relationships.
Title: Validator

Elements:
E1. Class "ValidatorsRegistry"
E2. Operation "getValidator" (inside E1)
E3. Operation "registerValidator" (inside E1)
E4. Operation "clearValidator" (inside E1)
E5. Operation "hasValidator" (inside E1)
E6. Class "ValidationRule"
E7. Operation "create" (inside E6)
E8. Operation "ValidationRule" (inside E6)
E9. Interface "Validator"
E10. Operation "validate" (inside E9)
E11. Operation "getName" (inside E9)
E12. Class "ValidationResult"
E13. Operation "parseAndSetErrorMessage" (inside E12)
E14. Class "NotEmptyValidator"
E15. Class "StringLengthValidator"
E16. Class "NumericRangeValidator"

Relationships:
R1. Dependency from E9 to E12 "after validate, return"
R2. Dependency from E9 to E6 "read the validation configuration from"
R3. InterfaceRealization from E14 to E9 "InterfaceRealization1"
R4. InterfaceRealization from E15 to E9 "InterfaceRealization1"
R5. InterfaceRealization from E16 to E9 "InterfaceRealization1"
