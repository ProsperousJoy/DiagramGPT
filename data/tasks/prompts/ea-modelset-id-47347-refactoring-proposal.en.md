Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 35 elements and 29 relationships.
Title: Refactoring Proposal

Elements:
E1. Label "Proposed Status 1) clear separation of different phases (compilation vs execution) 2) Different objects used for two semantically-different scopes, each containing only data/methods for specific code-pat 3) easier isolation/reuse/refactoring of code specific to only one of the two phases"
E2. Container "Compilation"
E3. Label "Compile-time"
E4. BusinessService "KnowledgeBuilder" (inside E2)
E5. BusinessService "CompositeKnowledgeBuilder" (inside E2)
E6. BusinessActor "Codegen/Jar creation (Kogito, kie-maven-plugin)"
E7. Label "Build Rules, Process, other, not using Assembler" (inside E2)
E8. BusinessObject "KnowledgeBuilder/KieCompileBase" (inside E2)
E9. Label "Always the same instance" (inside E2)
E10. BusinessObject "KnowledgeBuilder/KieCompileBase" (inside E2)
E11. Label "Build others, using Assembler" (inside E2)
E12. Container "Model-specific Kie Assembler Services" (inside E2)
E13. BusinessService "KieCompilerService" (inside E12)
E14. BusinessEvent "Jar creation"
E15. BusinessService "KieAssemblers" (inside E2)
E16. BusinessService "KieCompilerService" (inside E12)
E17. BusinessService "CompilationManager"
E18. BusinessService "KieCompilerService" (inside E12)
E19. Container "Runtime"
E20. BusinessEvent "In-memory class-loading"
E21. BusinessService "KnowledgeLoader" (inside E19)
E22. BusinessService "CompositeKnowledgeLoader" (inside E19)
E23. BusinessActor "Class usage (KieServer, Kogito execution)"
E24. Label "Load Rules, Process, other, not using Assembler" (inside E19)
E25. BusinessService "Runtime Manager"
E26. BusinessObject "KnowledgeLoader/KieRuntimeBase" (inside E19)
E27. Label "Always the same instance" (inside E19)
E28. Label "Run-time"
E29. BusinessObject "KnowledgeLoader/KieRuntimeBase" (inside E19)
E30. Label "Load others, using Loader" (inside E19)
E31. Container "Model-specific Kie Loader Services" (inside E19)
E32. BusinessService "KieLoaderService" (inside E31)
E33. BusinessService "KieLoaders" (inside E19)
E34. BusinessService "KieLoaderService" (inside E31)
E35. BusinessService "KieLoaderService" (inside E31)

Relationships:
R1. Triggering from E5 to E4
R2. Triggering from E5 to E15
R3. Line from E9 to E4
R4. Line from E8 to E9
R5. Triggering from E15 to E13
R6. Triggering from E15 to E16
R7. Triggering from E15 to E18
R8. Line from E10 to E9
R9. Triggering from E13 to E4
R10. Triggering from E16 to E4
R11. Triggering from E18 to E4
R12. Triggering from E6 to E5
R13. Triggering from E23 to E22
R14. Line from E19 to E25
R15. Triggering from E22 to E33
R16. Triggering from E22 to E21
R17. Line from E27 to E21
R18. Line from E26 to E27
R19. Triggering from E33 to E35
R20. Triggering from E33 to E32
R21. Triggering from E33 to E34
R22. Line from E29 to E27
R23. Triggering from E32 to E21
R24. Triggering from E34 to E21
R25. Triggering from E35 to E21
R26. Line from E17 to E2
R27. Triggering from E17 to E14
R28. Triggering from E17 to E20
R29. Triggering from E25 to E20
