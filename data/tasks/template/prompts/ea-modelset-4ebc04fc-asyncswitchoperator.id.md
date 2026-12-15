Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 7 elemen dan 8 hubungan.
Judul: AsyncSwitchOperator

Elemen:
E1. TechnologyFunction "IAsyncOperator"
E2. TechnologyFunction "AsyncSwitchOperator"
E3. Requirement "Async Messaging Pipelines With Branches"
E4. TechnologyFunction "IAsyncPipeline"
E5. TechnologyFunction "branch"
E6. TechnologyProcess "DoAsync()"
E7. TechnologyFunction "ISwitch switchLogic"

Hubungan:
R1. Realization dari E2 ke E3
R2. Specialization dari E2 ke E1
R3. Aggregation dari E2 ke E5 "[]"
R4. Composition dari E2 ke E6
R5. Aggregation dari E2 ke E7
R6. Specialization dari E5 ke E4
R7. Triggering dari E6 ke E5 "SendAsync()"
R8. Serving dari E7 ke E6 "work -> Branch name"
