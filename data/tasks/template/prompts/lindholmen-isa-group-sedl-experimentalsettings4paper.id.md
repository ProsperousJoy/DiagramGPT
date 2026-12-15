Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 15 elemen dan 15 hubungan.
Judul: ExperimentalSettings4Paper

Elemen:
E1. Class "Configuration"
E2. Class "Context"
E3. Class "ExperimentalSetting"
E4. Class "ExperimentalEnvironment"
E5. Class "ComputationEnvironment"
E6. Class "HardwarePlatform"
E7. Class "SoftwarePlatform"
E8. Class "Runtime"
E9. Class "Library"
E10. Class "OperatingSystem"
E11. Class "ArtifactSpecification"
E12. Class "Execution"
E13. Class "PhysicalEnvironment"
E14. Class "ExperimentalProcedure"
E15. Operation "execute" (di dalam E14)

Hubungan:
R1. Association dengan aggregation=composite dari E1 ke E2 "configuration_context_1"
R2. Association dengan aggregation=composite dari E1 ke E3
R3. Association dengan aggregation=composite dari E3 ke E4 "experimentalSetting_experimentalEnvironment_1"
R4. Generalization dari E5 ke E4
R5. Association dengan aggregation=composite dari E5 ke E6 "computationEnvironment_hardwarePlatform_1"
R6. Association dengan aggregation=composite dari E5 ke E7 "computationEnvironment_softwarePlatform_1"
R7. Association dengan aggregation=composite dari E7 ke E8 "softwarePlatform_runtime_1"
R8. Association dengan aggregation=composite dari E7 ke E9 "softwarePlatform_library_1"
R9. Association dengan aggregation=composite dari E7 ke E10 "softwarePlatform_operatingSystem_1"
R10. Generalization dari E8 ke E11
R11. Generalization dari E9 ke E11
R12. Generalization dari E10 ke E11
R13. Association dengan aggregation=composite dari E1 ke E12 "configuration_execution_1"
R14. Generalization dari E13 ke E4
R15. Association dengan aggregation=composite dari E1 ke E14 "configuration_experimentalProcedure_1"
