Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 23 elements and 21 relationships.
Title: Components

Elements:
E1. Principle "AsyncPipeline: no catch"
E2. Artifact "Type: Input Workpiece"
E3. Artifact "Type: Output Workpiece"
E4. TechnologyFunction "IStorage"
E5. Constraint "Uniqiue StorageID"
E6. Requirement "Catch"
E7. Label "- Just a convention - Same storageID always mean same storage for all operators"
E8. TechnologyFunction "ICatch"
E9. TechnologyFunction "IOperator"
E10. TechnologyFunction "ForkOperator"
E11. TechnologyFunction "IAsyncOperator"
E12. Artifact "flushInterval"
E13. TechnologyFunction "ISyncOperator"
E14. Label "ForkOperator" (inside E10)
E15. TechnologyFunction "SwitchOperator"
E16. TechnologyFunction "OnError(err error)"
E17. Label "SwitchOperator" (inside E15)
E18. TechnologyFunction "IWorkpiece"
E19. Label "Заготовка"
E20. TechnologyFunction "Pipeline"
E21. Label "Конвейер (абстрактный)"
E22. TechnologyFunction "SyncPipeline"
E23. TechnologyFunction "AsyncPipeline"

Relationships:
R1. Specialization from E13 to E9
R2. Aggregation from E13 to E8 "0-1"
R3. Association from E20 to E18
R4. Specialization from E15 to E13
R5. Line from E19 to E18
R6. Line from E21 to E20
R7. Realization from E8 to E6
R8. Specialization from E10 to E13
R9. Specialization from E23 to E20
R10. Aggregation from E23 to E11 "[]"
R11. Specialization from E22 to E13
R12. Specialization from E22 to E20
R13. Aggregation from E22 to E13 "[]"
R14. Line from E7 to E5
R15. Association from E4 to E5
R16. Association from E11 to E12
R17. Specialization from E11 to E9
R18. Composition from E11 to E16
R19. Association from E9 to E2
R20. Association from E9 to E3
R21. Association from E1 to E6
