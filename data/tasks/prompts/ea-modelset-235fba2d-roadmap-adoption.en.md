Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 16 relationships.
Title: Roadmap: Adoption

Elements:
E1. Gap "Migration of data to lightblue collections."
E2. Gap "Legacy consumers completely transition to lightblue."
E3. Plateau "Legacy (Current)"
E4. Plateau "Proxy movable data"
E5. Plateau "Proxy unmovable data"
E6. Plateau "lightblue"
E7. WorkPackage "TS6: Fancy Apps"
E8. WorkPackage "TS1: Core"
E9. WorkPackage "TS3: Aggregation"
E10. WorkPackage "TS5: RDBMS"
E11. WorkPackage "TS4: Async"
E12. WorkPackage "TS2: Documentation"

Relationships:
R1. Triggering from E3 to E4
R2. Association from E3 to E1
R3. Association from E4 to E1
R4. Association from E4 to E2
R5. Triggering from E4 to E5
R6. Association from E6 to E2
R7. Triggering from E5 to E6
R8. Association from E5 to E2
R9. Triggering from E8 to E11
R10. Triggering from E8 to E9
R11. Triggering from E8 to E12
R12. Triggering from E8 to E7
R13. Realization from E12 to E6
R14. Triggering from E9 to E10
R15. Realization from E9 to E4
R16. Realization from E10 to E5
