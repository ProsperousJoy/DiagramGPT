Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 10 elemen dan 8 hubungan.
Judul: SyncPipeline- Send()

Elemen:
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

Hubungan:
R1. Triggering dari E5 ke E9
R2. Flow dari E5 ke E4
R3. Triggering dari E2 ke E8
R4. Triggering dari E2 ke E3
R5. Association dari E7 ke E6
R6. Composition dari E1 ke E2
R7. Flow dari E10 ke E9 "error/work"
R8. Triggering dari E3 ke E5
