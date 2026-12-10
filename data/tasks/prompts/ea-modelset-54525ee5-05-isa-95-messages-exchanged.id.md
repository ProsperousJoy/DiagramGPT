Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 26 elemen dan 12 hubungan.
Judul: 05. ISA-95 messages exchanged

Elemen:
E1. Container "Instructions from ERP System"
E2. Container "Responses from MES"
E3. BusinessObject "Add new production schedule" (di dalam E1)
E4. BusinessObject "New schedule acceptance" (di dalam E2)
E5. DataObject "PROCESS" (di dalam E1)
E6. DataObject "ACKNOWLEDGE - ACCEPTED" (di dalam E2)
E7. DataObject "New schedule" (di dalam E5)
E8. DataObject "New schedule ID" (di dalam E6)
E9. BusinessObject "Production status request" (di dalam E1)
E10. BusinessObject "Production status" (di dalam E2)
E11. DataObject "GET" (di dalam E1)
E12. DataObject "SHOW" (di dalam E2)
E13. DataObject "Status requested" (di dalam E11)
E14. DataObject "Status" (di dalam E12)
E15. BusinessObject "Schedule revision" (di dalam E1)
E16. BusinessObject "Schedule revision confirmation" (di dalam E2)
E17. DataObject "SYNC CHANGE" (di dalam E1)
E18. DataObject "RESPOND" (di dalam E2)
E19. DataObject "Change requested" (di dalam E17)
E20. DataObject "Change made" (di dalam E18)
E21. BusinessObject "Add new equipment" (di dalam E1)
E22. BusinessObject "New equipment confirmation" (di dalam E2)
E23. DataObject "PROCESS" (di dalam E1)
E24. DataObject "ACKNOWLEDGE" (di dalam E2)
E25. DataObject "New equipment requested" (di dalam E23)
E26. DataObject "New equipment ID" (di dalam E24)

Hubungan:
R1. Realization dari E6 ke E4
R2. Realization dari E12 ke E10
R3. Realization dari E18 ke E16
R4. Realization dari E24 ke E22
R5. Association dari E3 ke E4
R6. Association dari E15 ke E16
R7. Association dari E9 ke E10
R8. Realization dari E5 ke E3
R9. Realization dari E11 ke E9
R10. Realization dari E17 ke E15
R11. Association dari E21 ke E22
R12. Realization dari E23 ke E21
