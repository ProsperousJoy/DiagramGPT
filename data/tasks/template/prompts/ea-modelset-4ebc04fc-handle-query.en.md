Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 26 elements and 28 relationships.
Title: Handle Query

Elements:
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

Relationships:
R1. Flow from E2 to E4 "command"
R2. Flow from E6 to E8
R3. Triggering from E8 to E9
R4. Flow from E8 to E4
R5. Flow from E19 to E20
R6. Serving from E19 to E15 "Flush()"
R7. Specialization from E19 to E22
R8. Flow from E20 to E21
R9. Flow from E21 to E23
R10. Flow from E23 to E24
R11. Flow from E24 to E25
R12. Flow from E25 to E26
R13. Triggering from E12 to E18
R14. Triggering from E7 to E12
R15. Triggering from E7 to E14
R16. Triggering from E7 to E10
R17. Triggering from E9 to E7
R18. Flow from E18 to E19 "Record"
R19. Triggering from E18 to E16
R20. Triggering from E18 to E17
R21. Triggering from E16 to E15
R22. Triggering from E15 to E13
R23. Triggering from E14 to E15
R24. Triggering from E17 to E7
R25. Flow from E4 to E6
R26. Flow from E4 to E11 "error/command"
R27. Specialization from E4 to E5
R28. Triggering from E10 to E15
