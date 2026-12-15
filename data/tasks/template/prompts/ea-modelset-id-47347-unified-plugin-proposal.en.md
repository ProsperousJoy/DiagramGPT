Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 17 elements and 13 relationships.
Title: Unified Plugin Proposal

Elements:
E1. BusinessService "FileSystem"
E2. Container "Model-specific Kie Loader Services"
E3. BusinessObject "Stored classes"
E4. BusinessService "KieLoaderService" (inside E2)
E5. BusinessService "Runtime Manager"
E6. BusinessEvent "In-memory class-loading"
E7. BusinessService "KnowledgeLoader"
E8. BusinessService "KieLoaderService" (inside E2)
E9. BusinessService "KieLoaderService" (inside E2)
E10. BusinessObject "Compiled classes"
E11. Container "Model-specific Kie Compiler Services"
E12. BusinessService "KieCompilerService" (inside E11)
E13. BusinessService "CompilationManager"
E14. BusinessService "KieCompilerService" (inside E11)
E15. BusinessService "KieCompilerService" (inside E11)
E16. BusinessObject "Compiled classes"
E17. BusinessEvent "Jar creation"

Relationships:
R1. Triggering from E13 to E12
R2. Triggering from E13 to E14
R3. Triggering from E13 to E15
R4. Triggering from E13 to E17
R5. Serving from E13 to E7
R6. Triggering from E5 to E4
R7. Triggering from E5 to E8
R8. Triggering from E5 to E9
R9. Triggering from E4 to E7
R10. Triggering from E8 to E7
R11. Triggering from E9 to E7
R12. Triggering from E7 to E6
R13. Serving from E1 to E7
