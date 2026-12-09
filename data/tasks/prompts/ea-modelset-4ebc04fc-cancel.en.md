Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 11 elements and 9 relationships.
Title: Cancel

Elements:
E1. Requirement "Cancel"
E2. TechnologyFunction "IOperator<Send to Bus>"
E3. Requirement "Backpressure"
E4. TechnologyFunction "Do()"
E5. Label "return fmt.Errorf("connection: %v: %w", connectionID, ErrAsyncOperatorAborted) // connection: clnt-id-768: aborted"
E6. TechnologyEvent "Request is cancelled"
E7. TechnologyProcess "Return wrapped ErrAborted"
E8. TechnologyFunction "ErrAborted"
E9. Principle "AsyncPuller: if operator returns any error - stop processing stdin/flush"
E10. Label "if errors.Is(err, ErrAsyncOperatorAborted)..."
E11. Label "No special processing"

Relationships:
R1. Composition from E2 to E4
R2. Realization from E2 to E3
R3. Triggering from E4 to E6
R4. Triggering from E6 to E7
R5. Association from E7 to E8
R6. Line from E5 to E7
R7. Line from E10 to E8
R8. Association from E9 to E8
R9. Line from E11 to E8
