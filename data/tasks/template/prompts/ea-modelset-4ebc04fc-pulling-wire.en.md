Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 22 elements and 20 relationships.
Title: Pulling Wire

Elements:
E1. Requirement "Pulling Wire"
E2. TechnologyFunction "IStorage"
E3. TechnologyFunction "IStorages"
E4. Principle "Pipeline uses single context (ctxext)"
E5. TechnologyFunction "IState"
E6. TechnologyProcess "Read State"
E7. Label "External"
E8. TechnologyFunction "WiredOperator: 1"
E9. TechnologyFunction "WiredOperator: 2"
E10. TechnologyFunction "IOperator: 1" (inside E8)
E11. Path "ctxout" (inside E8)
E12. TechnologyFunction "IOperator: 2" (inside E9)
E13. Path "ctxout: last" (inside E9)
E14. Path "ctxext"
E15. Path "ctxin"
E16. Path "stdin"
E17. Path "stdout" (inside E8)
E18. Node "go Puller: 1" (inside E8)
E19. Node "go Puller: 2" (inside E9)
E20. Path "stdout: last" (inside E9)
E21. TechnologyFunction "Pipeline.SendSync()/Pipeline.SendAsync()"
E22. TechnologyFunction "Pipeline"

Relationships:
R1. Flow from E3 to E6
R2. Flow from E5 to E10
R3. Flow from E6 to E5
R4. Flow from E18 to E17 "error/work"
R5. Triggering from E18 to E10 "Prepare()/DoSync()/DoAsync()/Flush()"
R6. Flow from E17 to E19 "error/work"
R7. Flow from E11 to E12
R8. Association from E11 to E4
R9. Composition from E22 to E21
R10. Flow from E21 to E16 "work"
R11. Triggering from E19 to E12
R12. Flow from E19 to E20 "error/work"
R13. Flow from E20 to E21 "error/<Sync>work"
R14. Association from E13 to E4
R15. Flow from E16 to E18
R16. Flow from E14 to E21
R17. Association from E14 to E15
R18. Line from E7 to E14
R19. Flow from E15 to E10
R20. Association from E4 to E15
