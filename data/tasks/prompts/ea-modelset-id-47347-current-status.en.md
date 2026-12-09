Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 20 elements and 15 relationships.
Title: Current Status

Elements:
E1. Label "Current Status 1) not clear separation of different phases (compilation vs execution) 2) Same objects (KnowledgeBuilder/KieBase) used for two semantically-different scopes, so containing data/methods for both code-pat 3) hard to isolate/reuse/refactor code specific to only one of the two phases"
E2. Container "Compilation+Runtime"
E3. Label "Build Rules, Process, other, not using Assembler" (inside E2)
E4. Label "Compile-time"
E5. BusinessService "KnowledgeBuilder" (inside E2)
E6. BusinessActor "Codegen/Jar creation (Kogito, kie-maven-plugin)"
E7. BusinessEvent "Jar creation"
E8. Label "Always the same instance" (inside E2)
E9. BusinessService "CompositeKnowledgeBuilder" (inside E2)
E10. Label "Build others, using Assembler" (inside E2)
E11. BusinessActor "Class usage (KieServer, Kogito execution)"
E12. BusinessObject "KnowledgeBuilder/KieCompileBase" (inside E2)
E13. Label "Run-time"
E14. BusinessObject "KnowledgeBuilder/KieCompileBase" (inside E2)
E15. Container "Model-specific Kie Assembler Services" (inside E2)
E16. BusinessEvent "In-memory class-loading"
E17. BusinessService "KieAssemblers" (inside E2)
E18. BusinessService "KieCompilerService" (inside E15)
E19. BusinessService "KieCompilerService" (inside E15)
E20. BusinessService "KieCompilerService" (inside E15)

Relationships:
R1. Line from E2 to E7
R2. Line from E2 to E16
R3. Triggering from E9 to E5
R4. Triggering from E9 to E17
R5. Line from E8 to E5
R6. Line from E12 to E8
R7. Triggering from E17 to E18
R8. Triggering from E17 to E19
R9. Triggering from E17 to E20
R10. Line from E14 to E8
R11. Triggering from E18 to E5
R12. Triggering from E19 to E5
R13. Triggering from E20 to E5
R14. Triggering from E6 to E9
R15. Triggering from E11 to E9
