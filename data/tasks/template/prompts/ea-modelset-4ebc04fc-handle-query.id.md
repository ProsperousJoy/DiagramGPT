Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 26 elemen dan 28 hubungan.
Judul: Handle Query

Elemen:
E1. Requirement "Projection Query"
E2. TechnologyProcess "Read commands from Bus"
E3. TechnologyFunction "IOperator<AnalyzePartitions>"
E4. TechnologyFunction "Projection Query Pipeline"
E5. TechnologyFunction "SyncPipeline"
E6. TechnologyFunction "IOperator<Validate Command>"
E7. TechnologyProcess "Read Projection partitions"
E8. TechnologyFunction "IOperator<Invoke Func>"
E9. TechnologyProcess "Build Temp Pipeline"
E10. TechnologyEvent "ctxin.Err() != nil"
E11. TechnologyProcess "Release() command"
E12. TechnologyEvent "New record"
E13. TechnologyProcess "Return work, err"
E14. TechnologyEvent "No new record"
E15. TechnologyProcess "Call TempPipeline.Close()"
E16. TechnologyEvent "err is not nil"
E17. TechnologyEvent "err is nil"
E18. TechnologyProcess "Call TempPipeline.Send()"
E19. TechnologyFunction "Temp Pipeline"
E20. TechnologyFunction "IOperator<Filter>"
E21. TechnologyFunction "IOperator<Enrichment>"
E22. TechnologyFunction "AsyncPipeline"
E23. TechnologyFunction "IOperator<Filter2>"
E24. TechnologyFunction "IOperator<Order>"
E25. TechnologyFunction "IOperator<Aggregate>"
E26. TechnologyFunction "IOperator<Send to Bus>"

Hubungan:
R1. Flow dari E2 ke E4 "command"
R2. Flow dari E6 ke E8
R3. Triggering dari E8 ke E9
R4. Flow dari E8 ke E4
R5. Flow dari E19 ke E20
R6. Serving dari E19 ke E15 "Flush()"
R7. Specialization dari E19 ke E22
R8. Flow dari E20 ke E21
R9. Flow dari E21 ke E23
R10. Flow dari E23 ke E24
R11. Flow dari E24 ke E25
R12. Flow dari E25 ke E26
R13. Triggering dari E12 ke E18
R14. Triggering dari E7 ke E12
R15. Triggering dari E7 ke E14
R16. Triggering dari E7 ke E10
R17. Triggering dari E9 ke E7
R18. Flow dari E18 ke E19 "Record"
R19. Triggering dari E18 ke E16
R20. Triggering dari E18 ke E17
R21. Triggering dari E16 ke E15
R22. Triggering dari E15 ke E13
R23. Triggering dari E14 ke E15
R24. Triggering dari E17 ke E7
R25. Flow dari E4 ke E6
R26. Flow dari E4 ke E11 "error/command"
R27. Specialization dari E4 ke E5
R28. Triggering dari E10 ke E15
