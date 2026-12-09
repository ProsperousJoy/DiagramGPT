Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 20 elemen dan 24 hubungan.
Judul: ForkOperator

Elemen:
E1. Principle "ForkOperator: no Prepare in branches"
E2. TechnologyFunction "ISyncOperator"
E3. Requirement "Fast Sync/Async Projectors"
E4. TechnologyFunction "ForkOperator"
E5. TechnologyFunction "Use original work"
E6. TechnologyFunction "ISyncOperator: branch"
E7. TechnologyFunction "IFork"
E8. TechnologyProcess "DoSync()"
E9. TechnologyFunction "Pick part if work"
E10. TechnologyProcess "Fork workpiece"
E11. Requirement "Validation"
E12. Artifact "forks []interface{}"
E13. TechnologyProcess "Send to all branches"
E14. TechnologyEvent "All branches finished"
E15. TechnologyEvent "Some branches fail"
E16. TechnologyFunction "error"
E17. TechnologyProcess "Prepare err"
E18. TechnologyProcess "ErrInBranches"
E19. TechnologyEvent "All branches are OK"
E20. TechnologyProcess "Return work, err"

Hubungan:
R1. Aggregation dari E4 ke E6 "[]"
R2. Aggregation dari E4 ke E7
R3. Specialization dari E4 ke E2
R4. Composition dari E4 ke E8
R5. Flow dari E13 ke E6 "forks[i]"
R6. Triggering dari E13 ke E14
R7. Access dengan accessType=Read dari E13 ke E12
R8. Triggering dari E19 ke E20
R9. Triggering dari E15 ke E17
R10. Composition dari E18 ke E16 "[]"
R11. Association dari E18 ke E17
R12. Serving dari E7 ke E10
R13. Triggering dari E10 ke E13
R14. Access dengan accessType=Write dari E10 ke E12
R15. Specialization dari E6 ke E2
R16. Flow dari E6 ke E14 "error/work/nil"
R17. Specialization dari E5 ke E7
R18. Realization dari E5 ke E3
R19. Specialization dari E9 ke E7
R20. Realization dari E9 ke E11
R21. Triggering dari E14 ke E19
R22. Triggering dari E14 ke E15
R23. Triggering dari E17 ke E20
R24. Triggering dari E8 ke E10
