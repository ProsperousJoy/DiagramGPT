Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 13 elemen dan 11 hubungan.
Judul: Handle Command

Elemen:
E1. Requirement "Serial Requests"
E2. Label "PLog write is ok but Sync Projections are not ok"
E3. TechnologyProcess "Read commands from Bus"
E4. Principle "On critical errors pipeline must be disassembled immediately"
E5. TechnologyFunction "Serial Request Pipeline"
E6. TechnologyFunction "IOperator<Validate Command>"
E7. TechnologyFunction "IOperator<Invoke Func>"
E8. TechnologyFunction "SyncPipeline"
E9. TechnologyFunction "IOperator<Validate Event>"
E10. TechnologyFunction "IOperator<Write Event to Log>"
E11. TechnologyFunction "IOperator<SyncProjections>"
E12. TechnologyFunction "IOperator<Send to Bus>"
E13. TechnologyProcess "Release() command"

Hubungan:
R1. Flow dari E9 ke E10
R2. Flow dari E6 ke E7
R3. Flow dari E7 ke E9
R4. Flow dari E10 ke E11
R5. Flow dari E11 ke E12
R6. Flow dari E3 ke E5 "command"
R7. Flow dari E5 ke E6
R8. Flow dari E5 ke E13 "command"
R9. Specialization dari E5 ke E8
R10. Association dari E4 ke R9
R11. Line dari E2 ke E4
