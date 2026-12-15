Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 16 elemen dan 5 hubungan.
Judul: Validator

Elemen:
E1. Class "ValidatorsRegistry"
E2. Operation "getValidator" (di dalam E1)
E3. Operation "registerValidator" (di dalam E1)
E4. Operation "clearValidator" (di dalam E1)
E5. Operation "hasValidator" (di dalam E1)
E6. Class "ValidationRule"
E7. Operation "create" (di dalam E6)
E8. Operation "ValidationRule" (di dalam E6)
E9. Interface "Validator"
E10. Operation "validate" (di dalam E9)
E11. Operation "getName" (di dalam E9)
E12. Class "ValidationResult"
E13. Operation "parseAndSetErrorMessage" (di dalam E12)
E14. Class "NotEmptyValidator"
E15. Class "StringLengthValidator"
E16. Class "NumericRangeValidator"

Hubungan:
R1. Dependency dari E9 ke E12 "after validate, return"
R2. Dependency dari E9 ke E6 "read the validation configuration from"
R3. InterfaceRealization dari E14 ke E9 "InterfaceRealization1"
R4. InterfaceRealization dari E15 ke E9 "InterfaceRealization1"
R5. InterfaceRealization dari E16 ke E9 "InterfaceRealization1"
