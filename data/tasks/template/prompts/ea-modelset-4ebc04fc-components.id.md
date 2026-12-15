Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 23 elemen dan 21 hubungan.
Judul: Components

Elemen:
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
E14. Label "ForkOperator" (di dalam E10)
E15. TechnologyFunction "SwitchOperator"
E16. TechnologyFunction "OnError(err error)"
E17. Label "SwitchOperator" (di dalam E15)
E18. TechnologyFunction "IWorkpiece"
E19. Label "Заготовка"
E20. TechnologyFunction "Pipeline"
E21. Label "Конвейер (абстрактный)"
E22. TechnologyFunction "SyncPipeline"
E23. TechnologyFunction "AsyncPipeline"

Hubungan:
R1. Specialization dari E13 ke E9
R2. Aggregation dari E13 ke E8 "0-1"
R3. Association dari E20 ke E18
R4. Specialization dari E15 ke E13
R5. Line dari E19 ke E18
R6. Line dari E21 ke E20
R7. Realization dari E8 ke E6
R8. Specialization dari E10 ke E13
R9. Specialization dari E23 ke E20
R10. Aggregation dari E23 ke E11 "[]"
R11. Specialization dari E22 ke E13
R12. Specialization dari E22 ke E20
R13. Aggregation dari E22 ke E13 "[]"
R14. Line dari E7 ke E5
R15. Association dari E4 ke E5
R16. Association dari E11 ke E12
R17. Specialization dari E11 ke E9
R18. Composition dari E11 ke E16
R19. Association dari E9 ke E2
R20. Association dari E9 ke E3
R21. Association dari E1 ke E6
