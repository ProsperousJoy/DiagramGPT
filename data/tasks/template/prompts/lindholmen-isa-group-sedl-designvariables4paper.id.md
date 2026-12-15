Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 23 elemen dan 13 hubungan.
Judul: DesignVariables4Paper

Elemen:
E1. Class "Variable"
E2. Class "Domain"
E3. Class "Nuisance"
E4. Class "IntensionDomain"
E5. Class "ExtensionDomain"
E6. Class "Level"
E7. Class "Outcome"
E8. Class "Factor"
E9. Class "NonControllableFactor"
E10. Class "ControllableFactor"
E11. Class "Constraint"
E12. Enumeration "VariableKind"
E13. EnumerationLiteral "Nominal" (di dalam E12)
E14. EnumerationLiteral "Ordinal" (di dalam E12)
E15. EnumerationLiteral "Scalar" (di dalam E12)
E16. Enumeration "FundamentalSet"
E17. EnumerationLiteral "N" (di dalam E16)
E18. EnumerationLiteral "Z" (di dalam E16)
E19. EnumerationLiteral "R" (di dalam E16)
E20. EnumerationLiteral "I" (di dalam E16)
E21. EnumerationLiteral "B" (di dalam E16)
E22. Class "FundamentalSetConstraint"
E23. Class "IntervalConstraint"

Hubungan:
R1. Generalization dari E4 ke E2
R2. Association dengan aggregation=composite dari E5 ke E6 "extensionDomain_level_1"
R3. Association dengan aggregation=composite dari E1 ke E2
R4. Generalization dari E3 ke E1
R5. Generalization dari E5 ke E2
R6. Generalization dari E7 ke E1
R7. Association dengan aggregation=composite dari E4 ke E11 "intensionDomain_constraint_1"
R8. Generalization dari E8 ke E1
R9. Generalization dari E10 ke E8
R10. Generalization dari E9 ke E8
R11. Association dari E22 ke E16 "A_fundamentalSetConstraint_fundamentalSet_1"
R12. Generalization dari E22 ke E11
R13. Generalization dari E23 ke E11
