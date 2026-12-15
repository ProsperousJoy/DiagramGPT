Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 20 elements and 24 relationships.
Title: ForkOperator

Elements:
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

Relationships:
R1. Aggregation from E4 to E6 "[]"
R2. Aggregation from E4 to E7
R3. Specialization from E4 to E2
R4. Composition from E4 to E8
R5. Flow from E13 to E6 "forks[i]"
R6. Triggering from E13 to E14
R7. Access with accessType=Read from E13 to E12
R8. Triggering from E19 to E20
R9. Triggering from E15 to E17
R10. Composition from E18 to E16 "[]"
R11. Association from E18 to E17
R12. Serving from E7 to E10
R13. Triggering from E10 to E13
R14. Access with accessType=Write from E10 to E12
R15. Specialization from E6 to E2
R16. Flow from E6 to E14 "error/work/nil"
R17. Specialization from E5 to E7
R18. Realization from E5 to E3
R19. Specialization from E9 to E7
R20. Realization from E9 to E11
R21. Triggering from E14 to E19
R22. Triggering from E14 to E15
R23. Triggering from E17 to E20
R24. Triggering from E8 to E10
