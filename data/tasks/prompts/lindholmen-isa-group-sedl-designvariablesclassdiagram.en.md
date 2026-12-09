Draw the following UML diagram in UML XMI. It has 24 elements and 13 relationships.
Title: DesignVariablesClassDiagram

Elements:
E1. Class "Variable"
E2. Class "Outcome"
E3. Class "Factor"
E4. Class "NonControllableFactor"
E5. Class "ControllableFactor"
E6. Enumeration "VariableKind"
E7. EnumerationLiteral "Scalar" (inside E6)
E8. EnumerationLiteral "Ordinal" (inside E6)
E9. EnumerationLiteral "Nominal" (inside E6)
E10. Class "Domain"
E11. Operation "isFinite" (inside E10)
E12. Class "ExtensionDomain"
E13. Class "Level"
E14. Class "IntensionDomain"
E15. Class "Constraint"
E16. Class "Nuisance"
E17. Class "IntervalConstraint"
E18. Class "FundamentalSetConstraint"
E19. Enumeration "FundamentalSet"
E20. EnumerationLiteral "N" (inside E19)
E21. EnumerationLiteral "Z" (inside E19)
E22. EnumerationLiteral "R" (inside E19)
E23. EnumerationLiteral "I" (inside E19)
E24. EnumerationLiteral "B" (inside E19)

Relationships:
R1. Generalization from E2 to E1
R2. Generalization from E3 to E1
R3. Generalization from E4 to E3
R4. Generalization from E5 to E3
R5. Association with aggregation=composite from E1 to E10
R6. Generalization from E12 to E10
R7. Generalization from E14 to E10
R8. Association with aggregation=composite from E12 to E13 "extensionDomain_level_1"
R9. Association with aggregation=composite from E14 to E15 "intensionDomain_constraint_1"
R10. Generalization from E16 to E1
R11. Generalization from E17 to E15
R12. Generalization from E18 to E15
R13. Association from E18 to E19 "A_fundamentalSetConstraint_fundamentalSet_1"
