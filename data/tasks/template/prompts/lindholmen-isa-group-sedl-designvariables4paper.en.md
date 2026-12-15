Draw the following UML diagram in UML XMI. It has 23 elements and 13 relationships.
Title: DesignVariables4Paper

Elements:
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
E13. EnumerationLiteral "Nominal" (inside E12)
E14. EnumerationLiteral "Ordinal" (inside E12)
E15. EnumerationLiteral "Scalar" (inside E12)
E16. Enumeration "FundamentalSet"
E17. EnumerationLiteral "N" (inside E16)
E18. EnumerationLiteral "Z" (inside E16)
E19. EnumerationLiteral "R" (inside E16)
E20. EnumerationLiteral "I" (inside E16)
E21. EnumerationLiteral "B" (inside E16)
E22. Class "FundamentalSetConstraint"
E23. Class "IntervalConstraint"

Relationships:
R1. Generalization from E4 to E2
R2. Association with aggregation=composite from E5 to E6 "extensionDomain_level_1"
R3. Association with aggregation=composite from E1 to E2
R4. Generalization from E3 to E1
R5. Generalization from E5 to E2
R6. Generalization from E7 to E1
R7. Association with aggregation=composite from E4 to E11 "intensionDomain_constraint_1"
R8. Generalization from E8 to E1
R9. Generalization from E10 to E8
R10. Generalization from E9 to E8
R11. Association from E22 to E16 "A_fundamentalSetConstraint_fundamentalSet_1"
R12. Generalization from E22 to E11
R13. Generalization from E23 to E11
