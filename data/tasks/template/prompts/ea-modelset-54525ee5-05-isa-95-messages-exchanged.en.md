Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 26 elements and 12 relationships.
Title: 05. ISA-95 messages exchanged

Elements:
E1. Container "Instructions from ERP System"
E2. Container "Responses from MES"
E3. BusinessObject "Add new production schedule" (inside E1)
E4. BusinessObject "New schedule acceptance" (inside E2)
E5. DataObject "PROCESS" (inside E1)
E6. DataObject "ACKNOWLEDGE - ACCEPTED" (inside E2)
E7. DataObject "New schedule" (inside E5)
E8. DataObject "New schedule ID" (inside E6)
E9. BusinessObject "Production status request" (inside E1)
E10. BusinessObject "Production status" (inside E2)
E11. DataObject "GET" (inside E1)
E12. DataObject "SHOW" (inside E2)
E13. DataObject "Status requested" (inside E11)
E14. DataObject "Status" (inside E12)
E15. BusinessObject "Schedule revision" (inside E1)
E16. BusinessObject "Schedule revision confirmation" (inside E2)
E17. DataObject "SYNC CHANGE" (inside E1)
E18. DataObject "RESPOND" (inside E2)
E19. DataObject "Change requested" (inside E17)
E20. DataObject "Change made" (inside E18)
E21. BusinessObject "Add new equipment" (inside E1)
E22. BusinessObject "New equipment confirmation" (inside E2)
E23. DataObject "PROCESS" (inside E1)
E24. DataObject "ACKNOWLEDGE" (inside E2)
E25. DataObject "New equipment requested" (inside E23)
E26. DataObject "New equipment ID" (inside E24)

Relationships:
R1. Realization from E6 to E4
R2. Realization from E12 to E10
R3. Realization from E18 to E16
R4. Realization from E24 to E22
R5. Association from E3 to E4
R6. Association from E15 to E16
R7. Association from E9 to E10
R8. Realization from E5 to E3
R9. Realization from E11 to E9
R10. Realization from E17 to E15
R11. Association from E21 to E22
R12. Realization from E23 to E21
