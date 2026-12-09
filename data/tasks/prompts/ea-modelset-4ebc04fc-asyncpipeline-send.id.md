Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 17 elemen dan 15 hubungan.
Judul: AsyncPipeline - Send()

Elemen:
E1. TechnologyFunction "AsyncPipeline"
E2. Requirement "Big Data Processing"
E3. TechnologyFunction "Pipeline.SendSync()/Pipeline.SendAsync()"
E4. TechnologyEvent "ctxext.Err() == nil"
E5. TechnologyProcess "Select"
E6. Path "stdin"
E7. Label "Built-in operator, installed by pipeline"
E8. Path "stdout"
E9. TechnologyFunction "IOperator<Releaser>"
E10. TechnologyEvent "ctxext.Err() != nil"
E11. TechnologyEvent "Written to stdin"
E12. TechnologyEvent "New item from stdout"
E13. TechnologyFunction "IWorkpiece.Release()"
E14. Requirement "Zero Allocation"
E15. TechnologyProcess "Return nil, nil"
E16. TechnologyProcess "Return nil, err"
E17. TechnologyFunction "Pipeline"

Hubungan:
R1. Triggering dari E3 ke E10
R2. Triggering dari E3 ke E4
R3. Composition dari E17 ke E3
R4. Flow dari E8 ke E5 "error"
R5. Triggering dari E5 ke E12
R6. Flow dari E5 ke E6 "work"
R7. Triggering dari E5 ke E11
R8. Triggering dari E12 ke E16
R9. Triggering dari E11 ke E15
R10. Flow dari E9 ke E8 "error"
R11. Triggering dari E9 ke E13
R12. Realization dari E13 ke E14
R13. Line dari E7 ke E9
R14. Triggering dari E4 ke E5
R15. Realization dari E1 ke E2
