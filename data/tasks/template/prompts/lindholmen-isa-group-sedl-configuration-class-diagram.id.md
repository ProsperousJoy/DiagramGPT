Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 37 elemen dan 38 hubungan.
Judul: Configuration Class Diagram

Elemen:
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
E18. EnumerationLiteral "Miscellaneous" (di dalam E17)
E19. EnumerationLiteral "MainResult" (di dalam E17)
E20. EnumerationLiteral "AdditionalEvidence" (di dalam E17)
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

Hubungan:
R1. Association dengan aggregation=composite dari E1 ke E2 "configuration_context_1"
R2. Association dengan aggregation=composite dari E1 ke E3 "configuration_experimentalProcedure_1"
R3. Association dengan aggregation=composite dari E1 ke E4
R4. Association dengan aggregation=composite dari E1 ke E5 "configuration_experimentalInputs_1"
R5. Association dengan aggregation=composite dari E1 ke E6 "configuration_experimentalOutputs_1"
R6. Association dengan aggregation=composite dari E1 ke E7 "configuration_parameter_1"
R7. Generalization dari E8 ke E9
R8. Association dengan aggregation=composite dari E37 ke E9 "experimentalProcedure_experimentalTask_1"
R9. Generalization dari E10 ke E7
R10. Association dengan aggregation=composite dari E10 ke E7 "complexParameter_parameter_1"
R11. Association dengan aggregation=composite dari E4 ke E11 "experimentalSetting_experimentalEnvironment_1"
R12. Generalization dari E12 ke E11
R13. Association dengan aggregation=composite dari E12 ke E13 "computationEnvironment_hardwarePlatform_1"
R14. Association dengan aggregation=composite dari E12 ke E14 "computationEnvironment_softwarePlatform_1"
R15. Association dengan aggregation=composite dari E6 ke E16 "sexperimentalOutputs_inputDataSource_1"
R16. Association dengan aggregation=composite dari E5 ke E15 "sexperimentalInputs_inputDataSource_1"
R17. Association dengan aggregation=composite dari E14 ke E21 "softwarePlatform_runtime_1"
R18. Association dengan aggregation=composite dari E14 ke E22 "softwarePlatform_library_1"
R19. Association dengan aggregation=composite dari E14 ke E23 "softwarePlatform_operatingSystem_1"
R20. Generalization dari E21 ke E24
R21. Generalization dari E22 ke E24
R22. Generalization dari E23 ke E24
R23. Generalization dari E25 ke E7
R24. Association dengan aggregation=composite dari E15 ke E26 "inputDataSource_fileSpecification_1"
R25. Association dengan aggregation=composite dari E16 ke E26 "outputDataSource_fileSpecification_1"
R26. Association dengan aggregation=composite dari E26 ke E27 "fileSpecification_fileFormatSpecification_1"
R27. Association dengan aggregation=composite dari E1 ke E28 "configuration_execution_1"
R28. Association dengan aggregation=composite dari E15 ke E29 "inputDataSource_variableValuation_1"
R29. Generalization dari E30 ke E34
R30. Generalization dari E33 ke E34
R31. Generalization dari E31 ke E34
R32. Generalization dari E32 ke E34
R33. Association dengan aggregation=shared dari E9 ke E34 "A_experimentalTask_experimentalTaskType_1"
R34. Generalization dari E35 ke E34
R35. Association dengan aggregation=composite dari E36 ke E16
R36. Association dengan aggregation=composite dari E36 ke E15
R37. Association dengan aggregation=composite dari E27 ke E36
R38. Generalization dari E37 ke E3
