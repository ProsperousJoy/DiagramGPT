Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 11 elemen dan 9 hubungan.
Judul: Steel production process

Elemen:
E1. BusinessFunction "Production"
E2. BusinessActor "Production center"
E3. BusinessFunction "Logistics"
E4. Grouping "Logistics processes"
E5. Grouping "Physical production processes"
E6. TechnologyProcess "Processing raw materials" (di dalam E5)
E7. TechnologyProcess "Steel making" (di dalam E5)
E8. TechnologyProcess "Casting" (di dalam E5)
E9. TechnologyProcess "Rolling" (di dalam E5)
E10. TechnologyProcess "Storage" (di dalam E4)
E11. TechnologyProcess "Transportation" (di dalam E4)

Hubungan:
R1. Realization dari E5 ke E1
R2. Triggering dari E8 ke E9
R3. Triggering dari E6 ke E7
R4. Triggering dari E9 ke E10
R5. Triggering dari E7 ke E8
R6. Assignment dari E2 ke E1
R7. Assignment dari E2 ke E3
R8. Realization dari E4 ke E3
R9. Triggering dari E10 ke E11
