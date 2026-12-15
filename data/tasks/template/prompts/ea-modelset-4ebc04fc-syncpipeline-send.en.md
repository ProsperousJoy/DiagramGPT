Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 10 elements and 8 relationships.
Title: SyncPipeline- Send()

Elements:
E1. TechnologyFunction "SyncPipeline"
E2. TechnologyFunction "SyncPipeline.Send()"
E3. TechnologyEvent "ctxext.Err() == nil"
E4. Path "stdin"
E5. TechnologyProcess "Send"
E6. Requirement "Pipeline as Operator"
E7. Constraint "SyncPipeline must have only one workpiece inside"
E8. TechnologyEvent "ctxext.Err() != nil"
E9. TechnologyProcess "Wait and return"
E10. Path "stdout: last"

Relationships:
R1. Triggering from E5 to E9
R2. Flow from E5 to E4
R3. Triggering from E2 to E8
R4. Triggering from E2 to E3
R5. Association from E7 to E6
R6. Composition from E1 to E2
R7. Flow from E10 to E9 "error/work"
R8. Triggering from E3 to E5
