Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 8 elemen dan 10 hubungan.
Judul: ServiceOperator

Elemen:
E1. Label (tanpa label)
E2. TechnologyFunction "ISyncOperator"
E3. TechnologyFunction "ServiceOperator"
E4. TechnologyFunction "IService"
E5. TechnologyProcess "Close()"
E6. Node "go IService.Run(ctx)"
E7. TechnologyProcess "Prepare()"
E8. TechnologyProcess "DoSync()"

Hubungan:
R1. Specialization dari E3 ke E2
R2. Aggregation dari E3 ke E4
R3. Composition dari E3 ke E7
R4. Composition dari E3 ke E8
R5. Composition dari E3 ke E5
R6. Triggering dari E7 ke E4 "Prepare()"
R7. Triggering dari E8 ke E6 "go"
R8. Association dari E5 ke E6 "waits for"
R9. Triggering dari E5 ke E4 "Stop()"
R10. Triggering dari E6 ke E4 "IService.Run(ctx)"
