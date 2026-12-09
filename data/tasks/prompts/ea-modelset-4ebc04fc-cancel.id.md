Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 11 elemen dan 9 hubungan.
Judul: Cancel

Elemen:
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

Hubungan:
R1. Composition dari E2 ke E4
R2. Realization dari E2 ke E3
R3. Triggering dari E4 ke E6
R4. Triggering dari E6 ke E7
R5. Association dari E7 ke E8
R6. Line dari E5 ke E7
R7. Line dari E10 ke E8
R8. Association dari E9 ke E8
R9. Line dari E11 ke E8
