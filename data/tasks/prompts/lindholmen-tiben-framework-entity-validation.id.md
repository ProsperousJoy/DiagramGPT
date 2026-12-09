Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 6 elemen dan 3 hubungan.
Judul: Entity validation

Elemen:
E1. Class "ValidationResult"
E2. Class "EntityValidator"
E3. Operation "validate" (di dalam E2)
E4. Class "EntityValidationResult"
E5. Operation "EntityValidationResult" (di dalam E4)
E6. Class "ValidatorsRegistry"

Hubungan:
R1. Association dari E4 ke E1 "entityValidationResult_validationResult_1"
R2. Dependency dari E2 ke E4 "store validation results into"
R3. Dependency dari E2 ke E6 "retrieve validator used for validation using"
