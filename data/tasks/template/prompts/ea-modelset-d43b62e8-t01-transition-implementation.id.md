Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 13 elemen dan 11 hubungan.
Judul: T01 Transition Implementation

Elemen:
E1. Goal "Rapid Restoration of Services with minimal impact on Client Business Operations"
E2. Goal "Improve Co-ordination and the Processes that contribute to SLA Achievement"
E3. Capability "Service Desk Capability"
E4. Capability "ITSM Process Capability"
E5. Plateau "Baseline As-is Architecture"
E6. Plateau "New ITSM Solution Architecture"
E7. Plateau "Service Desk Architecture" (di dalam E6)
E8. Plateau "ITSM Process Architecture" (di dalam E6)
E9. WorkPackage "Implement Service Desk"
E10. WorkPackage "Implement ITSM Processes"
E11. ImplementationEvent "Program Start"
E12. ImplementationEvent "Service Desk and ITSM Capability Implementation"
E13. ImplementationEvent "Program End"

Hubungan:
R1. Realization dari E3 ke E1
R2. Realization dari E4 ke E2
R3. Triggering dari E7 ke E8
R4. Realization dari E7 ke E3
R5. Realization dari E8 ke E4
R6. Triggering dari E11 ke E12
R7. Triggering dari E12 ke E13
R8. Triggering dari E5 ke E6
R9. Realization dari E10 ke E8
R10. Triggering dari E9 ke E10
R11. Realization dari E9 ke E7
