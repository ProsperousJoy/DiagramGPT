Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 22 elemen dan 20 hubungan.
Judul: Pulling Wire

Elemen:
E1. Requirement "Pulling Wire"
E2. TechnologyFunction "IStorage"
E3. TechnologyFunction "IStorages"
E4. Principle "Pipeline uses single context (ctxext)"
E5. TechnologyFunction "IState"
E6. TechnologyProcess "Read State"
E7. Label "External"
E8. TechnologyFunction "WiredOperator: 1"
E9. TechnologyFunction "WiredOperator: 2"
E10. TechnologyFunction "IOperator: 1" (di dalam E8)
E11. Path "ctxout" (di dalam E8)
E12. TechnologyFunction "IOperator: 2" (di dalam E9)
E13. Path "ctxout: last" (di dalam E9)
E14. Path "ctxext"
E15. Path "ctxin"
E16. Path "stdin"
E17. Path "stdout" (di dalam E8)
E18. Node "go Puller: 1" (di dalam E8)
E19. Node "go Puller: 2" (di dalam E9)
E20. Path "stdout: last" (di dalam E9)
E21. TechnologyFunction "Pipeline.SendSync()/Pipeline.SendAsync()"
E22. TechnologyFunction "Pipeline"

Hubungan:
R1. Flow dari E3 ke E6
R2. Flow dari E5 ke E10
R3. Flow dari E6 ke E5
R4. Flow dari E18 ke E17 "error/work"
R5. Triggering dari E18 ke E10 "Prepare()/DoSync()/DoAsync()/Flush()"
R6. Flow dari E17 ke E19 "error/work"
R7. Flow dari E11 ke E12
R8. Association dari E11 ke E4
R9. Composition dari E22 ke E21
R10. Flow dari E21 ke E16 "work"
R11. Triggering dari E19 ke E12
R12. Flow dari E19 ke E20 "error/work"
R13. Flow dari E20 ke E21 "error/<Sync>work"
R14. Association dari E13 ke E4
R15. Flow dari E16 ke E18
R16. Flow dari E14 ke E21
R17. Association dari E14 ke E15
R18. Line dari E7 ke E14
R19. Flow dari E15 ke E10
R20. Association dari E4 ke E15
