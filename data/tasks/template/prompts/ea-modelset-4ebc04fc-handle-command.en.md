Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 13 elements and 11 relationships.
Title: Handle Command

Elements:
E1. Requirement "Serial Requests"
E2. Label "PLog write is ok but Sync Projections are not ok"
E3. TechnologyProcess "Read commands from Bus"
E4. Principle "On critical errors pipeline must be disassembled immediately"
E5. TechnologyFunction "Serial Request Pipeline"
E6. TechnologyFunction "IOperator<Validate Command>"
E7. TechnologyFunction "IOperator<Invoke Func>"
E8. TechnologyFunction "SyncPipeline"
E9. TechnologyFunction "IOperator<Validate Event>"
E10. TechnologyFunction "IOperator<Write Event to Log>"
E11. TechnologyFunction "IOperator<SyncProjections>"
E12. TechnologyFunction "IOperator<Send to Bus>"
E13. TechnologyProcess "Release() command"

Relationships:
R1. Flow from E9 to E10
R2. Flow from E6 to E7
R3. Flow from E7 to E9
R4. Flow from E10 to E11
R5. Flow from E11 to E12
R6. Flow from E3 to E5 "command"
R7. Flow from E5 to E6
R8. Flow from E5 to E13 "command"
R9. Specialization from E5 to E8
R10. Association from E4 to R9
R11. Line from E2 to E4
