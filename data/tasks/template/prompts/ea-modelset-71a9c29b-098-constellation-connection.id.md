Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 30 hubungan.
Judul: 098_Constellation_Connection

Elemen:
E1. Node "CN1"
E2. TechnologyInterface "Constellation CN1 9000" (di dalam E1)
E3. Node "CN2"
E4. Node "CN3"
E5. TechnologyInterface "Constellation CN2 9000" (di dalam E3)
E6. TechnologyInterface "Constellation CN3 9000" (di dalam E4)
E7. Node "Gateway"
E8. TechnologyInterface "Constellation GW 9000" (di dalam E7)
E9. Node "CN4"
E10. Node "CN5"
E11. TechnologyInterface "Constellation CN4 9000" (di dalam E9)
E12. TechnologyInterface "Constellation CN5 9000" (di dalam E10)

Hubungan:
R1. Flow dari E2 ke E11
R2. Flow dari E2 ke E5
R3. Flow dari E2 ke E12
R4. Flow dari E2 ke E8
R5. Flow dari E2 ke E6
R6. Flow dari E5 ke E2
R7. Flow dari E5 ke E11
R8. Flow dari E5 ke E12
R9. Flow dari E5 ke E6
R10. Flow dari E5 ke E8
R11. Flow dari E6 ke E11
R12. Flow dari E6 ke E5
R13. Flow dari E6 ke E12
R14. Flow dari E6 ke E8
R15. Flow dari E6 ke E2
R16. Flow dari E11 ke E2
R17. Flow dari E11 ke E5
R18. Flow dari E11 ke E12
R19. Flow dari E11 ke E6
R20. Flow dari E11 ke E8
R21. Flow dari E12 ke E2
R22. Flow dari E12 ke E5
R23. Flow dari E12 ke E11
R24. Flow dari E12 ke E6
R25. Flow dari E12 ke E8
R26. Flow dari E8 ke E2
R27. Flow dari E8 ke E5
R28. Flow dari E8 ke E6
R29. Flow dari E8 ke E11
R30. Flow dari E8 ke E12
