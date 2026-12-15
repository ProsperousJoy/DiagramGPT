Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 35 elemen dan 29 hubungan.
Judul: Refactoring Proposal

Elemen:
E1. Label "Proposed Status 1) clear separation of different phases (compilation vs execution) 2) Different objects used for two semantically-different scopes, each containing only data/methods for specific code-pat 3) easier isolation/reuse/refactoring of code specific to only one of the two phases"
E2. Container "Compilation"
E3. Label "Compile-time"
E4. BusinessService "KnowledgeBuilder" (di dalam E2)
E5. BusinessService "CompositeKnowledgeBuilder" (di dalam E2)
E6. BusinessActor "Codegen/Jar creation (Kogito, kie-maven-plugin)"
E7. Label "Build Rules, Process, other, not using Assembler" (di dalam E2)
E8. BusinessObject "KnowledgeBuilder/KieCompileBase" (di dalam E2)
E9. Label "Always the same instance" (di dalam E2)
E10. BusinessObject "KnowledgeBuilder/KieCompileBase" (di dalam E2)
E11. Label "Build others, using Assembler" (di dalam E2)
E12. Container "Model-specific Kie Assembler Services" (di dalam E2)
E13. BusinessService "KieCompilerService" (di dalam E12)
E14. BusinessEvent "Jar creation"
E15. BusinessService "KieAssemblers" (di dalam E2)
E16. BusinessService "KieCompilerService" (di dalam E12)
E17. BusinessService "CompilationManager"
E18. BusinessService "KieCompilerService" (di dalam E12)
E19. Container "Runtime"
E20. BusinessEvent "In-memory class-loading"
E21. BusinessService "KnowledgeLoader" (di dalam E19)
E22. BusinessService "CompositeKnowledgeLoader" (di dalam E19)
E23. BusinessActor "Class usage (KieServer, Kogito execution)"
E24. Label "Load Rules, Process, other, not using Assembler" (di dalam E19)
E25. BusinessService "Runtime Manager"
E26. BusinessObject "KnowledgeLoader/KieRuntimeBase" (di dalam E19)
E27. Label "Always the same instance" (di dalam E19)
E28. Label "Run-time"
E29. BusinessObject "KnowledgeLoader/KieRuntimeBase" (di dalam E19)
E30. Label "Load others, using Loader" (di dalam E19)
E31. Container "Model-specific Kie Loader Services" (di dalam E19)
E32. BusinessService "KieLoaderService" (di dalam E31)
E33. BusinessService "KieLoaders" (di dalam E19)
E34. BusinessService "KieLoaderService" (di dalam E31)
E35. BusinessService "KieLoaderService" (di dalam E31)

Hubungan:
R1. Triggering dari E5 ke E4
R2. Triggering dari E5 ke E15
R3. Line dari E9 ke E4
R4. Line dari E8 ke E9
R5. Triggering dari E15 ke E13
R6. Triggering dari E15 ke E16
R7. Triggering dari E15 ke E18
R8. Line dari E10 ke E9
R9. Triggering dari E13 ke E4
R10. Triggering dari E16 ke E4
R11. Triggering dari E18 ke E4
R12. Triggering dari E6 ke E5
R13. Triggering dari E23 ke E22
R14. Line dari E19 ke E25
R15. Triggering dari E22 ke E33
R16. Triggering dari E22 ke E21
R17. Line dari E27 ke E21
R18. Line dari E26 ke E27
R19. Triggering dari E33 ke E35
R20. Triggering dari E33 ke E32
R21. Triggering dari E33 ke E34
R22. Line dari E29 ke E27
R23. Triggering dari E32 ke E21
R24. Triggering dari E34 ke E21
R25. Triggering dari E35 ke E21
R26. Line dari E17 ke E2
R27. Triggering dari E17 ke E14
R28. Triggering dari E17 ke E20
R29. Triggering dari E25 ke E20
