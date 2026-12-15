Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 15 elemen dan 15 hubungan.
Judul: EA-SAS Lite Project Assessment

Elemen:
E1. BusinessService "[SAS] Provide EA Feedback <<Lite Projects>>"
E2. BusinessInteraction "BRM Facilitated Stakeholder Meeting" (di dalam E1)
E3. BusinessEvent "EA Requests SAS Feedback"
E4. OrJunction "Junction" (di dalam E1)
E5. BusinessObject "SAS Lite Project EA Assessment"
E6. BusinessProcess "Draft EA Assessment" (di dalam E1)
E7. BusinessInteraction "SAS Peer Review" (di dalam E1)
E8. BusinessProcess "Finalize EA Assessment" (di dalam E1)
E9. Principle "GC EA Principles"
E10. Principle "ESDC EA Principles"
E11. BusinessCollaboration "SAS Peer Review Team"
E12. Assessment "SAS Lite Assessment"
E13. BusinessRole "Assigned Enterprise Architect" (di dalam E11)
E14. BusinessRole "Peer Enterprise Architect" (di dalam E11)
E15. Goal "Reduce Technical Debt"

Hubungan:
R1. Triggering dari E3 ke E4
R2. Association dari E9 ke E6
R3. Association dari E10 ke E6
R4. Influence dari E1 ke E12
R5. Triggering dari E2 ke E6
R6. Triggering dari E7 ke E8
R7. Triggering dari E4 ke E2
R8. Triggering dari E4 ke E6
R9. Triggering dari E6 ke E7
R10. Realization dari E6 ke E15
R11. Access dengan accessType=Write dari E8 ke E5
R12. Assignment dari E11 ke E7
R13. Assignment dari E13 ke E8
R14. Assignment dari E13 ke E6
R15. Assignment dari E13 ke E2
