Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 16 elements and 13 relationships.
Title: AsyncPuller

Elements:
E1. TechnologyFunction "AsyncPuller"
E2. TechnologyProcess "Select stdin/timer"
E3. TechnologyEvent "Stdin closed"
E4. TechnologyEvent "Flush needed"
E5. TechnologyEvent "work"
E6. TechnologyEvent "error"
E7. Grouping "AsyncPuller Requirements"
E8. Principle "AsyncPuller: check ctxin.Err() all the time" (inside E7)
E9. Principle "AsyncPipeline operator may return nil" (inside E7)
E10. Principle "AsyncPuller: if ctxin.Err() - stop processing stdin/flush" (inside E7)
E11. Principle "nil's are not passed through WiredOperators" (inside E7)
E12. Principle "AsyncPuller: if operator returns any error - stop processing stdin/flush" (inside E7)
E13. TechnologyProcess "Call IOperator.Flush()"
E14. TechnologyProcess "Call IOperator.Close()"
E15. TechnologyProcess "Close stdout"
E16. Path "stdout"

Relationships:
R1. Triggering from E1 to E2
R2. Triggering from E3 to E13
R3. Triggering from E15 to E16 "close"
R4. Association from E5 to E7
R5. Triggering from E2 to E5
R6. Triggering from E2 to E3
R7. Triggering from E2 to E4
R8. Triggering from E2 to E6
R9. Association from E4 to E7
R10. Association from E6 to E7
R11. Association from E9 to E11
R12. Triggering from E14 to E15
R13. Triggering from E13 to E14
