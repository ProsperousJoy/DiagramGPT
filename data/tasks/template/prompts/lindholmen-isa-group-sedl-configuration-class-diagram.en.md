Draw the following UML diagram in UML XMI. It has 37 elements and 38 relationships.
Title: Configuration Class Diagram

Elements:
E1. Class "Configuration"
E2. Class "Context"
E3. Class "ExperimentalProcedure"
E4. Class "ExperimentalSetting"
E5. Class "ExperimentalInputs"
E6. Class "ExperimentalOutputs"
E7. Class "Parameter"
E8. Class "CommandExperimentalTask"
E9. Class "ExperimentalTask"
E10. Class "ComplexParameter"
E11. Class "ExperimentalEnvironment"
E12. Class "ComputationEnvironment"
E13. Class "HardwarePlatform"
E14. Class "SoftwarePlatform"
E15. Class "InputDataSource"
E16. Class "OutputDataSource"
E17. Enumeration "OutputDataSourceRole"
E18. EnumerationLiteral "Miscellaneous" (inside E17)
E19. EnumerationLiteral "MainResult" (inside E17)
E20. EnumerationLiteral "AdditionalEvidence" (inside E17)
E21. Class "Runtime"
E22. Class "Library"
E23. Class "OperatingSystem"
E24. Class "ArtifactSpecification"
E25. Class "SimpleParameter"
E26. Class "FileSpecification"
E27. Class "FileFormatSpecification"
E28. Class "Execution"
E29. Class "VariableValuation"
E30. Class "Preprocessing"
E31. Class "Treatment"
E32. Class "Measurement"
E33. Class "Postprocessing"
E34. Class "ExperimentalTaskType"
E35. Class "TreatmentAndMeasurement"
E36. Class "File"
E37. Class "TaskBasedExperimentalProcedure"

Relationships:
R1. Association with aggregation=composite from E1 to E2 "configuration_context_1"
R2. Association with aggregation=composite from E1 to E3 "configuration_experimentalProcedure_1"
R3. Association with aggregation=composite from E1 to E4
R4. Association with aggregation=composite from E1 to E5 "configuration_experimentalInputs_1"
R5. Association with aggregation=composite from E1 to E6 "configuration_experimentalOutputs_1"
R6. Association with aggregation=composite from E1 to E7 "configuration_parameter_1"
R7. Generalization from E8 to E9
R8. Association with aggregation=composite from E37 to E9 "experimentalProcedure_experimentalTask_1"
R9. Generalization from E10 to E7
R10. Association with aggregation=composite from E10 to E7 "complexParameter_parameter_1"
R11. Association with aggregation=composite from E4 to E11 "experimentalSetting_experimentalEnvironment_1"
R12. Generalization from E12 to E11
R13. Association with aggregation=composite from E12 to E13 "computationEnvironment_hardwarePlatform_1"
R14. Association with aggregation=composite from E12 to E14 "computationEnvironment_softwarePlatform_1"
R15. Association with aggregation=composite from E6 to E16 "sexperimentalOutputs_inputDataSource_1"
R16. Association with aggregation=composite from E5 to E15 "sexperimentalInputs_inputDataSource_1"
R17. Association with aggregation=composite from E14 to E21 "softwarePlatform_runtime_1"
R18. Association with aggregation=composite from E14 to E22 "softwarePlatform_library_1"
R19. Association with aggregation=composite from E14 to E23 "softwarePlatform_operatingSystem_1"
R20. Generalization from E21 to E24
R21. Generalization from E22 to E24
R22. Generalization from E23 to E24
R23. Generalization from E25 to E7
R24. Association with aggregation=composite from E15 to E26 "inputDataSource_fileSpecification_1"
R25. Association with aggregation=composite from E16 to E26 "outputDataSource_fileSpecification_1"
R26. Association with aggregation=composite from E26 to E27 "fileSpecification_fileFormatSpecification_1"
R27. Association with aggregation=composite from E1 to E28 "configuration_execution_1"
R28. Association with aggregation=composite from E15 to E29 "inputDataSource_variableValuation_1"
R29. Generalization from E30 to E34
R30. Generalization from E33 to E34
R31. Generalization from E31 to E34
R32. Generalization from E32 to E34
R33. Association with aggregation=shared from E9 to E34 "A_experimentalTask_experimentalTaskType_1"
R34. Generalization from E35 to E34
R35. Association with aggregation=composite from E36 to E16
R36. Association with aggregation=composite from E36 to E15
R37. Association with aggregation=composite from E27 to E36
R38. Generalization from E37 to E3
