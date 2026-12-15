Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 27 elements and 30 relationships.
Title: find-retrieve-evidence-interaction

Elements:
E1. BusinessInteraction "Find and Retrieve Evidence"
E2. BusinessProcess "Provide Evidence" (inside E1)
E3. BusinessProcess "Check Request Legitimacy" (inside E2)
E4. BusinessProcess "Extract Evidence" (inside E2)
E5. BusinessProcess "Transmit Evidence" (inside E2)
E6. BusinessProcess "Identify Required Evidence" (inside E1)
E7. BusinessProcess "Discover Data Provider" (inside E1)
E8. BusinessProcess "Receive Evidence" (inside E1)
E9. BusinessProcess "Request Evidence" (inside E1)
E10. BusinessFunction "Cross-Border Evidence Provision"
E11. BusinessFunction "Procedure and Evidence Management"
E12. BusinessFunction "Data Provider Management"
E13. BusinessFunction "Evidence Semantics Management"
E14. BusinessFunction "Cross-Border Evidence Exchange"
E15. BusinessFunction "Evidence Management"
E16. BusinessFunction "Evidence Transmission" (inside E10)
E17. BusinessFunction "Procedure and Evidence Mapping" (inside E11)
E18. BusinessFunction "Data Provider Discovery" (inside E12)
E19. BusinessFunction "Evidence Semantics Mapping" (inside E13)
E20. BusinessFunction "Evidence Delivery" (inside E14)
E21. BusinessFunction "Evidence Extraction" (inside E15)
E22. BusinessFunction "Evidence Management" (inside E11)
E23. BusinessFunction "Evidence Request Management" (inside E10)
E24. BusinessFunction "DP Capability Registration" (inside E12)
E25. BusinessFunction "Evidence Request Delivery" (inside E14)
E26. BusinessRole "Data Consumer"
E27. BusinessRole "Data Provider"

Relationships:
R1. Flow from E7 to E9
R2. Flow from E6 to E7
R3. Flow from E9 to E2
R4. Flow from E2 to E8
R5. Flow from E3 to E4
R6. Flow from E4 to E5
R7. Assignment from E26 to E11
R8. Assignment from E26 to E14
R9. Assignment from E26 to E13
R10. Assignment from E26 to E12
R11. Assignment from E27 to E15
R12. Assignment from E27 to E10
R13. Assignment from E27 to E14
R14. Assignment from E27 to E13
R15. Assignment from E27 to E12
R16. Serving from E19 to E7
R17. Serving from E19 to E5
R18. Serving from E19 to E9
R19. Serving from E19 to E8
R20. Serving from E19 to E3
R21. Serving from E18 to E7
R22. Serving from E20 to E5
R23. Serving from E20 to E8
R24. Serving from E25 to E3
R25. Serving from E25 to E9
R26. Serving from E21 to E4
R27. Serving from E16 to E5
R28. Serving from E23 to E3
R29. Serving from E17 to E6
R30. Serving from E22 to E8
