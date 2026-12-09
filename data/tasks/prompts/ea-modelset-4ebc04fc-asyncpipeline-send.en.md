Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 17 elements and 15 relationships.
Title: AsyncPipeline - Send()

Elements:
E1. TechnologyFunction "AsyncPipeline"
E2. Requirement "Big Data Processing"
E3. TechnologyFunction "Pipeline.SendSync()/Pipeline.SendAsync()"
E4. TechnologyEvent "ctxext.Err() == nil"
E5. TechnologyProcess "Select"
E6. Path "stdin"
E7. Label "Built-in operator, installed by pipeline"
E8. Path "stdout"
E9. TechnologyFunction "IOperator<Releaser>"
E10. TechnologyEvent "ctxext.Err() != nil"
E11. TechnologyEvent "Written to stdin"
E12. TechnologyEvent "New item from stdout"
E13. TechnologyFunction "IWorkpiece.Release()"
E14. Requirement "Zero Allocation"
E15. TechnologyProcess "Return nil, nil"
E16. TechnologyProcess "Return nil, err"
E17. TechnologyFunction "Pipeline"

Relationships:
R1. Triggering from E3 to E10
R2. Triggering from E3 to E4
R3. Composition from E17 to E3
R4. Flow from E8 to E5 "error"
R5. Triggering from E5 to E12
R6. Flow from E5 to E6 "work"
R7. Triggering from E5 to E11
R8. Triggering from E12 to E16
R9. Triggering from E11 to E15
R10. Flow from E9 to E8 "error"
R11. Triggering from E9 to E13
R12. Realization from E13 to E14
R13. Line from E7 to E9
R14. Triggering from E4 to E5
R15. Realization from E1 to E2
