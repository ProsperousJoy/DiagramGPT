Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 20 elemen dan 15 hubungan.
Judul: Current Status

Elemen:
E1. Label "Current Status 1) not clear separation of different phases (compilation vs execution) 2) Same objects (KnowledgeBuilder/KieBase) used for two semantically-different scopes, so containing data/methods for both code-pat 3) hard to isolate/reuse/refactor code specific to only one of the two phases"
E2. Container "Compilation+Runtime"
E3. Label "Build Rules, Process, other, not using Assembler" (di dalam E2)
E4. Label "Compile-time"
E5. BusinessService "KnowledgeBuilder" (di dalam E2)
E6. BusinessActor "Codegen/Jar creation (Kogito, kie-maven-plugin)"
E7. BusinessEvent "Jar creation"
E8. Label "Always the same instance" (di dalam E2)
E9. BusinessService "CompositeKnowledgeBuilder" (di dalam E2)
E10. Label "Build others, using Assembler" (di dalam E2)
E11. BusinessActor "Class usage (KieServer, Kogito execution)"
E12. BusinessObject "KnowledgeBuilder/KieCompileBase" (di dalam E2)
E13. Label "Run-time"
E14. BusinessObject "KnowledgeBuilder/KieCompileBase" (di dalam E2)
E15. Container "Model-specific Kie Assembler Services" (di dalam E2)
E16. BusinessEvent "In-memory class-loading"
E17. BusinessService "KieAssemblers" (di dalam E2)
E18. BusinessService "KieCompilerService" (di dalam E15)
E19. BusinessService "KieCompilerService" (di dalam E15)
E20. BusinessService "KieCompilerService" (di dalam E15)

Hubungan:
R1. Line dari E2 ke E7
R2. Line dari E2 ke E16
R3. Triggering dari E9 ke E5
R4. Triggering dari E9 ke E17
R5. Line dari E8 ke E5
R6. Line dari E12 ke E8
R7. Triggering dari E17 ke E18
R8. Triggering dari E17 ke E19
R9. Triggering dari E17 ke E20
R10. Line dari E14 ke E8
R11. Triggering dari E18 ke E5
R12. Triggering dari E19 ke E5
R13. Triggering dari E20 ke E5
R14. Triggering dari E6 ke E9
R15. Triggering dari E11 ke E9
