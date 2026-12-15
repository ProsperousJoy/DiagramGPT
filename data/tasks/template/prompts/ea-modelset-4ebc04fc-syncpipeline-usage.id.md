Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 17 elemen dan 19 hubungan.
Judul: SyncPipeline - Usage

Elemen:
E1. Principle "SyncPipeline: one work in -> one item out"
E2. Constraint "SyncPipeline must have only one workpiece inside"
E3. Principle "SyncPipeline operator MUST NOT return anything DoSync()"
E4. Principle "SyncPipeline operators MUST NOT ask for flush"
E5. Requirement "Pipeline as Operator"
E6. Artifact "Operators"
E7. Path "ctxext"
E8. TechnologyProcess "Build Sync Pipeline"
E9. TechnologyProcess "Call Send()"
E10. TechnologyEvent "err == nil"
E11. TechnologyEvent "err != nil"
E12. Label "Outwork - that's the difference with Async"
E13. TechnologyProcess "Process outWork"
E14. TechnologyProcess "Has more items for pipe"
E15. TechnologyEvent "Want to quit"
E16. TechnologyProcess "Call Close()"
E17. Label "Pipeline - Close()" (di dalam E16)

Hubungan:
R1. Triggering dari E9 ke E11
R2. Triggering dari E9 ke E10
R3. Triggering dari E11 ke E16
R4. Triggering dari E13 ke E14
R5. Triggering dari E13 ke E15
R6. Triggering dari E14 ke E9
R7. Triggering dari E8 ke E9
R8. Access dengan accessType=Read dari E8 ke E6
R9. Triggering dari E15 ke E16
R10. Line dari E12 ke E13
R11. Association dari E7 ke E8
R12. Association dari E4 ke E6
R13. Association dari E4 ke E2
R14. Association dari E3 ke E6
R15. Association dari E3 ke E2
R16. Influence dari E5 ke E2
R17. Influence dari E5 ke E1
R18. Influence dari E1 ke E2
R19. Triggering dari E10 ke E13
