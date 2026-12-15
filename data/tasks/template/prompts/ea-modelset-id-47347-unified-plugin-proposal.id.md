Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 17 elemen dan 13 hubungan.
Judul: Unified Plugin Proposal

Elemen:
E1. BusinessService "FileSystem"
E2. Container "Model-specific Kie Loader Services"
E3. BusinessObject "Stored classes"
E4. BusinessService "KieLoaderService" (di dalam E2)
E5. BusinessService "Runtime Manager"
E6. BusinessEvent "In-memory class-loading"
E7. BusinessService "KnowledgeLoader"
E8. BusinessService "KieLoaderService" (di dalam E2)
E9. BusinessService "KieLoaderService" (di dalam E2)
E10. BusinessObject "Compiled classes"
E11. Container "Model-specific Kie Compiler Services"
E12. BusinessService "KieCompilerService" (di dalam E11)
E13. BusinessService "CompilationManager"
E14. BusinessService "KieCompilerService" (di dalam E11)
E15. BusinessService "KieCompilerService" (di dalam E11)
E16. BusinessObject "Compiled classes"
E17. BusinessEvent "Jar creation"

Hubungan:
R1. Triggering dari E13 ke E12
R2. Triggering dari E13 ke E14
R3. Triggering dari E13 ke E15
R4. Triggering dari E13 ke E17
R5. Serving dari E13 ke E7
R6. Triggering dari E5 ke E4
R7. Triggering dari E5 ke E8
R8. Triggering dari E5 ke E9
R9. Triggering dari E4 ke E7
R10. Triggering dari E8 ke E7
R11. Triggering dari E9 ke E7
R12. Triggering dari E7 ke E6
R13. Serving dari E1 ke E7
