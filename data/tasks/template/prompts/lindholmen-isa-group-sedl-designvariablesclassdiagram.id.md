Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 24 elemen dan 13 hubungan.
Judul: DesignVariablesClassDiagram

Elemen:
E1. Class "Variable"
E2. Class "Outcome"
E3. Class "Factor"
E4. Class "NonControllableFactor"
E5. Class "ControllableFactor"
E6. Enumeration "VariableKind"
E7. EnumerationLiteral "Scalar" (di dalam E6)
E8. EnumerationLiteral "Ordinal" (di dalam E6)
E9. EnumerationLiteral "Nominal" (di dalam E6)
E10. Class "Domain"
E11. Operation "isFinite" (di dalam E10)
E12. Class "ExtensionDomain"
E13. Class "Level"
E14. Class "IntensionDomain"
E15. Class "Constraint"
E16. Class "Nuisance"
E17. Class "IntervalConstraint"
E18. Class "FundamentalSetConstraint"
E19. Enumeration "FundamentalSet"
E20. EnumerationLiteral "N" (di dalam E19)
E21. EnumerationLiteral "Z" (di dalam E19)
E22. EnumerationLiteral "R" (di dalam E19)
E23. EnumerationLiteral "I" (di dalam E19)
E24. EnumerationLiteral "B" (di dalam E19)

Hubungan:
R1. Generalization dari E2 ke E1
R2. Generalization dari E3 ke E1
R3. Generalization dari E4 ke E3
R4. Generalization dari E5 ke E3
R5. Association dengan aggregation=composite dari E1 ke E10
R6. Generalization dari E12 ke E10
R7. Generalization dari E14 ke E10
R8. Association dengan aggregation=composite dari E12 ke E13 "extensionDomain_level_1"
R9. Association dengan aggregation=composite dari E14 ke E15 "intensionDomain_constraint_1"
R10. Generalization dari E16 ke E1
R11. Generalization dari E17 ke E15
R12. Generalization dari E18 ke E15
R13. Association dari E18 ke E19 "A_fundamentalSetConstraint_fundamentalSet_1"
