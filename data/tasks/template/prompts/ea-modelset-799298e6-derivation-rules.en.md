Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 17 elements and 13 relationships.
Title: Derivation Rules

Elements:
E1. Label "DR01 e DR08"
E2. Label "DR05 e DR06"
E3. BusinessActor "a"
E4. BusinessProcess "c2"
E5. BusinessProcess "b"
E6. BusinessProcess "a"
E7. BusinessProcess "c"
E8. BusinessProcess "c1"
E9. Label "DR02, DR04 e DR07"
E10. ApplicationService "c"
E11. ApplicationComponent "a"
E12. ApplicationFunction "b"
E13. TechnologyService "c"
E14. Label "DR03"
E15. BusinessProcess "c"
E16. ApplicationFunction "a"
E17. ApplicationService "b"

Relationships:
R1. Specialization from E6 to E5
R2. Triggering from E6 to E5
R3. Specialization from E5 to E7
R4. Triggering from E5 to E7
R5. Flow from E5 to E8
R6. Assignment from E11 to E12
R7. Triggering from E11 to E12
R8. Realization from E12 to E10
R9. Realization from E16 to E17
R10. Serving from E17 to E15
R11. Serving from E13 to E12
R12. Assignment from E3 to E5
R13. Flow from E4 to E5
