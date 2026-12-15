Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 11 elemen dan 9 hubungan.
Judul: 02 Production and Logistics of ArchiMetal

Elemen:
E1. BusinessFunction "Production"
E2. BusinessActor "Production Center"
E3. BusinessFunction "Logistics"
E4. Grouping "Physical Production Processes"
E5. Grouping "Logistics Processes"
E6. TechnologyProcess "Processing Raw Materials" (di dalam E4)
E7. TechnologyProcess "Steel Making" (di dalam E4)
E8. TechnologyProcess "Casting" (di dalam E4)
E9. TechnologyProcess "Rolling" (di dalam E4)
E10. TechnologyProcess "Storage" (di dalam E5)
E11. TechnologyProcess "Transportation" (di dalam E5)

Hubungan:
R1. Assignment dari E2 ke E1
R2. Assignment dari E2 ke E3
R3. Realization dari E5 ke E3
R4. Triggering dari E10 ke E11
R5. Realization dari E4 ke E1
R6. Triggering dari E6 ke E7
R7. Triggering dari E7 ke E8
R8. Triggering dari E8 ke E9
R9. Triggering dari E9 ke E10
