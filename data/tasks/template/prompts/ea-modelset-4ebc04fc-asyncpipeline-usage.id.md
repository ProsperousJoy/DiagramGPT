Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 11 elemen dan 10 hubungan.
Judul: AsyncPipeline - Usage

Elemen:
E1. Artifact "Operators"
E2. Path "ctxext"
E3. TechnologyProcess "Build Async Pipeline"
E4. Principle "AsyncPipeline: work does not come out, errs only"
E5. TechnologyProcess "Call Send()"
E6. Label "AsyncPipeline - Send()" (di dalam E5)
E7. TechnologyEvent "err == nil"
E8. TechnologyEvent "err != nil"
E9. TechnologyEvent "Has more items"
E10. TechnologyEvent "Want to quit"
E11. TechnologyProcess "Call Close()"

Hubungan:
R1. Triggering dari E3 ke E5
R2. Access dengan accessType=Read dari E3 ke E1
R3. Triggering dari E5 ke E8
R4. Triggering dari E5 ke E7
R5. Triggering dari E8 ke E11
R6. Triggering dari E9 ke E5
R7. Triggering dari E10 ke E11
R8. Association dari E2 ke E3
R9. Triggering dari E7 ke E10
R10. Triggering dari E7 ke E9
