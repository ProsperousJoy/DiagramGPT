Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 19 hubungan.
Judul: Actors Overview

Elemen:
E1. BusinessActor "Wild River Control Department"
E2. BusinessInterface "Media"
E3. BusinessActor "Public Relations" (di dalam E1)
E4. BusinessActor "Administration" (di dalam E1)
E5. BusinessRole "Citizens"
E6. BusinessInterface "Phone"
E7. BusinessActor "IT Department" (di dalam E1)
E8. BusinessActor "Zone West" (di dalam E1)
E9. BusinessActor "Zone East" (di dalam E1)
E10. BusinessActor "Zone North" (di dalam E1)
E11. BusinessActor "Zone South" (di dalam E1)
E12. BusinessActor "Director" (di dalam E8)
E13. BusinessActor "Director" (di dalam E9)
E14. BusinessActor "Director" (di dalam E10)
E15. BusinessActor "Director" (di dalam E11)
E16. BusinessActor "Logistics Department" (di dalam E1)

Hubungan:
R1. Aggregation dari E4 ke E3
R2. Flow dari E3 ke E5
R3. Association dari E10 ke E11
R4. Serving dari E7 ke E4
R5. Serving dari E7 ke E8
R6. Serving dari E7 ke E10
R7. Serving dari E7 ke E11
R8. Serving dari E7 ke E9
R9. Serving dari E16 ke E8
R10. Serving dari E16 ke E9
R11. Serving dari E16 ke E11
R12. Serving dari E16 ke E10
R13. Association dari E11 ke E8
R14. Association dari E8 ke E9
R15. Association dari E6 ke E3
R16. Triggering dari E6 ke E5
R17. Association dari E2 ke E3
R18. Triggering dari E2 ke E5
R19. Flow dari E5 ke E3
