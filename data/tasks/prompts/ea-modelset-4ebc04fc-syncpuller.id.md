Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 8 elemen dan 7 hubungan.
Judul: SyncPuller

Elemen:
E1. TechnologyFunction "SyncPuller"
E2. TechnologyProcess "range stdin"
E3. TechnologyEvent "work"
E4. TechnologyEvent "End"
E5. Principle "SyncPipeline operator MUST NOT return anything DoSync()"
E6. TechnologyProcess "Call IOperator.Close()"
E7. TechnologyProcess "Close stdout"
E8. Path "stdout"

Hubungan:
R1. Triggering dari E1 ke E2
R2. Triggering dari E4 ke E6
R3. Association dari E5 ke E3
R4. Triggering dari E7 ke E8 "close()"
R5. Triggering dari E2 ke E4
R6. Triggering dari E2 ke E3
R7. Triggering dari E6 ke E7
