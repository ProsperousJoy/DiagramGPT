Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 8 elements and 10 relationships.
Title: ServiceOperator

Elements:
E1. Label (no label)
E2. TechnologyFunction "ISyncOperator"
E3. TechnologyFunction "ServiceOperator"
E4. TechnologyFunction "IService"
E5. TechnologyProcess "Close()"
E6. Node "go IService.Run(ctx)"
E7. TechnologyProcess "Prepare()"
E8. TechnologyProcess "DoSync()"

Relationships:
R1. Specialization from E3 to E2
R2. Aggregation from E3 to E4
R3. Composition from E3 to E7
R4. Composition from E3 to E8
R5. Composition from E3 to E5
R6. Triggering from E7 to E4 "Prepare()"
R7. Triggering from E8 to E6 "go"
R8. Association from E5 to E6 "waits for"
R9. Triggering from E5 to E4 "Stop()"
R10. Triggering from E6 to E4 "IService.Run(ctx)"
