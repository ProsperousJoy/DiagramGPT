Draw the following UML diagram in UML XMI. It has 22 elements and 24 relationships.
Title: ExperimentalDesignClassDiagram

Elements:
E1. Class "ExperimentalDesign"
E2. Class "FullySpecifiedExperimentalDesign"
E3. Class "PredefinedExperimentalDesign"
E4. Operation "getFullSpecification" (inside E3)
E5. Class "AssignmentMethod"
E6. Class "Group"
E7. Class "ExperimentalProtocolStep"
E8. Class "Measurement"
E9. Class "Treatment"
E10. Class "Variable"
E11. Class "VariableValuation"
E12. Class "Sizing"
E13. Class "LiteralSizing"
E14. Class "AnalysisSpecificationGroup"
E15. Class "Level"
E16. Class "ExperimentalProtocol"
E17. Enumeration "ProtocolScheme"
E18. EnumerationLiteral "Sequential" (inside E17)
E19. EnumerationLiteral "Random" (inside E17)
E20. Class "ProtocolConstraint"
E21. Class "Precedence"
E22. Class "EvenSizing"

Relationships:
R1. Generalization from E2 to E1
R2. Generalization from E3 to E1
R3. Association with aggregation=composite from E2 to E5
R4. Association from E7 to E6 "experimentalProtocolStep_group_1"
R5. Generalization from E9 to E7
R6. Generalization from E8 to E7
R7. Association with aggregation=shared from E8 to E10
R8. Association with aggregation=shared from E11 to E10
R9. Association with aggregation=composite from E6 to E12
R10. Generalization from E13 to E12
R11. Association with aggregation=composite from E1 to E14
R12. Association with aggregation=shared from E11 to E15 "variableValuation_level_1"
R13. Association with aggregation=composite from E6 to E11 "group_variableValuation"
R14. Association with aggregation=composite from E9 to E11 "treatment_variableValuation_1"
R15. Association with aggregation=composite from E2 to E6 "fullySpecifiedExperimentalDesign_group_1"
R16. Association with aggregation=composite from E2 to E16 "fullySpecifiedExperimentalDesign_experimentalProtocol_1"
R17. Association with aggregation=composite from E16 to E7 "experimentalProtocol_experimentalProtocolStep_1"
R18. Association from E16 to E20 "experimentalProtocol_protocolConstraint_1"
R19. Generalization from E21 to E20
R20. Association from E21 to E7 "precedence_experimentalProtocolStep_1"
R21. Association from E21 to E7 "precedence_experimentalProtocolStep_2"
R22. Generalization from E22 to E12
R23. Association with aggregation=shared from E10 to E5
R24. Association with aggregation=shared from E10 to E2
