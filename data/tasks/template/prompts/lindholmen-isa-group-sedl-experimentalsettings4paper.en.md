Draw the following UML diagram in UML XMI. It has 15 elements and 15 relationships.
Title: ExperimentalSettings4Paper

Elements:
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
E15. Operation "execute" (inside E14)

Relationships:
R1. Association with aggregation=composite from E1 to E2 "configuration_context_1"
R2. Association with aggregation=composite from E1 to E3
R3. Association with aggregation=composite from E3 to E4 "experimentalSetting_experimentalEnvironment_1"
R4. Generalization from E5 to E4
R5. Association with aggregation=composite from E5 to E6 "computationEnvironment_hardwarePlatform_1"
R6. Association with aggregation=composite from E5 to E7 "computationEnvironment_softwarePlatform_1"
R7. Association with aggregation=composite from E7 to E8 "softwarePlatform_runtime_1"
R8. Association with aggregation=composite from E7 to E9 "softwarePlatform_library_1"
R9. Association with aggregation=composite from E7 to E10 "softwarePlatform_operatingSystem_1"
R10. Generalization from E8 to E11
R11. Generalization from E9 to E11
R12. Generalization from E10 to E11
R13. Association with aggregation=composite from E1 to E12 "configuration_execution_1"
R14. Generalization from E13 to E4
R15. Association with aggregation=composite from E1 to E14 "configuration_experimentalProcedure_1"
