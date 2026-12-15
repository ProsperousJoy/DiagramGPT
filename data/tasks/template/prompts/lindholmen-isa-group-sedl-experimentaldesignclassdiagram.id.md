Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 22 elemen dan 24 hubungan.
Judul: ExperimentalDesignClassDiagram

Elemen:
E1. Class "ExperimentalDesign"
E2. Class "FullySpecifiedExperimentalDesign"
E3. Class "PredefinedExperimentalDesign"
E4. Operation "getFullSpecification" (di dalam E3)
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
E18. EnumerationLiteral "Sequential" (di dalam E17)
E19. EnumerationLiteral "Random" (di dalam E17)
E20. Class "ProtocolConstraint"
E21. Class "Precedence"
E22. Class "EvenSizing"

Hubungan:
R1. Generalization dari E2 ke E1
R2. Generalization dari E3 ke E1
R3. Association dengan aggregation=composite dari E2 ke E5
R4. Association dari E7 ke E6 "experimentalProtocolStep_group_1"
R5. Generalization dari E9 ke E7
R6. Generalization dari E8 ke E7
R7. Association dengan aggregation=shared dari E8 ke E10
R8. Association dengan aggregation=shared dari E11 ke E10
R9. Association dengan aggregation=composite dari E6 ke E12
R10. Generalization dari E13 ke E12
R11. Association dengan aggregation=composite dari E1 ke E14
R12. Association dengan aggregation=shared dari E11 ke E15 "variableValuation_level_1"
R13. Association dengan aggregation=composite dari E6 ke E11 "group_variableValuation"
R14. Association dengan aggregation=composite dari E9 ke E11 "treatment_variableValuation_1"
R15. Association dengan aggregation=composite dari E2 ke E6 "fullySpecifiedExperimentalDesign_group_1"
R16. Association dengan aggregation=composite dari E2 ke E16 "fullySpecifiedExperimentalDesign_experimentalProtocol_1"
R17. Association dengan aggregation=composite dari E16 ke E7 "experimentalProtocol_experimentalProtocolStep_1"
R18. Association dari E16 ke E20 "experimentalProtocol_protocolConstraint_1"
R19. Generalization dari E21 ke E20
R20. Association dari E21 ke E7 "precedence_experimentalProtocolStep_1"
R21. Association dari E21 ke E7 "precedence_experimentalProtocolStep_2"
R22. Generalization dari E22 ke E12
R23. Association dengan aggregation=shared dari E10 ke E5
R24. Association dengan aggregation=shared dari E10 ke E2
