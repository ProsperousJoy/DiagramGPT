Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 8 elements and 7 relationships.
Title: SyncPuller

Elements:
E1. TechnologyFunction "SyncPuller"
E2. TechnologyProcess "range stdin"
E3. TechnologyEvent "work"
E4. TechnologyEvent "End"
E5. Principle "SyncPipeline operator MUST NOT return anything DoSync()"
E6. TechnologyProcess "Call IOperator.Close()"
E7. TechnologyProcess "Close stdout"
E8. Path "stdout"

Relationships:
R1. Triggering from E1 to E2
R2. Triggering from E4 to E6
R3. Association from E5 to E3
R4. Triggering from E7 to E8 "close()"
R5. Triggering from E2 to E4
R6. Triggering from E2 to E3
R7. Triggering from E6 to E7
