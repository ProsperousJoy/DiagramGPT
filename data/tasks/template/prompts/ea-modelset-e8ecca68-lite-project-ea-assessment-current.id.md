Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 24 elemen dan 22 hubungan.
Judul: Lite Project EA Assessment (CURRENT)

Elemen:
E1. Label "ESDC Lite Project EA Assessment Process"
E2. Label "DRAFT"
E3. Label "Diagram Audience: EA Team (SAS, IA, AER) Diagram Purpose: For discussion purposes only (e.g. HOW EARB should be lead by SA)"
E4. Label "v0.1.20230127"
E5. BusinessService "[SAS] Provide EA Feedback <<Lite Projects>>"
E6. BusinessInteraction "BRM Facilitated Stakeholder Meeting" (di dalam E5)
E7. BusinessRole "Lite Project Team" (di dalam E5)
E8. BusinessEvent "Lite Project Proposed"
E9. BusinessEvent "EA Requests SAS Feedback"
E10. OrJunction "Junction" (di dalam E5)
E11. BusinessObject "SAS Lite Project EA Assessment"
E12. BusinessProcess "Create Teams Chat Group" (di dalam E5)
E13. BusinessProcess "Draft EA Assessment" (di dalam E5)
E14. BusinessInteraction "SAS Peer Review" (di dalam E5)
E15. BusinessProcess "Finalize EA Assessment" (di dalam E5)
E16. SystemSoftware "PMIS (Project Management Info System)"
E17. SystemSoftware "Azure DevOps"
E18. BusinessCollaboration "SAS Peer Review Team"
E19. BusinessRole "Assigned Enterprise Architect" (di dalam E18)
E20. BusinessRole "Peer Enterprise Architect" (di dalam E18)
E21. Principle "GC EA Principles"
E22. Principle "ESDC EA Principles"
E23. Assessment "SAS Lite Assessment"
E24. Goal "Reduce Technical Debt"

Hubungan:
R1. Triggering dari E9 ke E10
R2. Association dari E21 ke E13
R3. Association dari E22 ke E13
R4. Influence dari E5 ke E23
R5. Triggering dari E6 ke E13
R6. Triggering dari E14 ke E15
R7. Triggering dari E10 ke E6
R8. Triggering dari E10 ke E12
R9. Triggering dari E13 ke E14
R10. Realization dari E13 ke E24
R11. Access dengan accessType=Write dari E15 ke E11
R12. Assignment dari E7 ke E6
R13. Triggering dari E12 ke E13
R14. Association dari E12 ke E7
R15. Association dari E12 ke E18
R16. Assignment dari E18 ke E14
R17. Assignment dari E18 ke E15
R18. Assignment dari E18 ke E6
R19. Assignment dari E19 ke E13
R20. Triggering dari E8 ke E9
R21. Serving dari E17 ke E9
R22. Flow dari E16 ke E8
