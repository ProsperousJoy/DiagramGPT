Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 13 hubungan.
Judul: AsyncPuller

Elemen:
E1. TechnologyFunction "AsyncPuller"
E2. TechnologyProcess "Select stdin/timer"
E3. TechnologyEvent "Stdin closed"
E4. TechnologyEvent "Flush needed"
E5. TechnologyEvent "work"
E6. TechnologyEvent "error"
E7. Grouping "AsyncPuller Requirements"
E8. Principle "AsyncPuller: check ctxin.Err() all the time" (di dalam E7)
E9. Principle "AsyncPipeline operator may return nil" (di dalam E7)
E10. Principle "AsyncPuller: if ctxin.Err() - stop processing stdin/flush" (di dalam E7)
E11. Principle "nil's are not passed through WiredOperators" (di dalam E7)
E12. Principle "AsyncPuller: if operator returns any error - stop processing stdin/flush" (di dalam E7)
E13. TechnologyProcess "Call IOperator.Flush()"
E14. TechnologyProcess "Call IOperator.Close()"
E15. TechnologyProcess "Close stdout"
E16. Path "stdout"

Hubungan:
R1. Triggering dari E1 ke E2
R2. Triggering dari E3 ke E13
R3. Triggering dari E15 ke E16 "close"
R4. Association dari E5 ke E7
R5. Triggering dari E2 ke E5
R6. Triggering dari E2 ke E3
R7. Triggering dari E2 ke E4
R8. Triggering dari E2 ke E6
R9. Association dari E4 ke E7
R10. Association dari E6 ke E7
R11. Association dari E9 ke E11
R12. Triggering dari E14 ke E15
R13. Triggering dari E13 ke E14
