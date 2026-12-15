Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 13 elements and 11 relationships.
Title: T01 Transition Implementation

Elements:
E1. Goal "Rapid Restoration of Services with minimal impact on Client Business Operations"
E2. Goal "Improve Co-ordination and the Processes that contribute to SLA Achievement"
E3. Capability "Service Desk Capability"
E4. Capability "ITSM Process Capability"
E5. Plateau "Baseline As-is Architecture"
E6. Plateau "New ITSM Solution Architecture"
E7. Plateau "Service Desk Architecture" (inside E6)
E8. Plateau "ITSM Process Architecture" (inside E6)
E9. WorkPackage "Implement Service Desk"
E10. WorkPackage "Implement ITSM Processes"
E11. ImplementationEvent "Program Start"
E12. ImplementationEvent "Service Desk and ITSM Capability Implementation"
E13. ImplementationEvent "Program End"

Relationships:
R1. Realization from E3 to E1
R2. Realization from E4 to E2
R3. Triggering from E7 to E8
R4. Realization from E7 to E3
R5. Realization from E8 to E4
R6. Triggering from E11 to E12
R7. Triggering from E12 to E13
R8. Triggering from E5 to E6
R9. Realization from E10 to E8
R10. Triggering from E9 to E10
R11. Realization from E9 to E7
