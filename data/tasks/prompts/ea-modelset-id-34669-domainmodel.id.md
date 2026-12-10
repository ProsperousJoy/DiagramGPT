Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 11 elemen dan 6 hubungan.
Judul: DomainModel

Elemen:
E1. Grouping "Identity BC"
E2. BusinessObject "Tenant" (di dalam E1)
E3. BusinessObject "User" (di dalam E1)
E4. BusinessObject "Member" (di dalam E1)
E5. BusinessObject "Group" (di dalam E1)
E6. BusinessObject "Role" (di dalam E1)
E7. Container "LEGEND"
E8. Label (tanpa label) (di dalam E7)
E9. Label "Aggregates from this Application/Bounded Context" (di dalam E7)
E10. Label (tanpa label) (di dalam E7)
E11. Label "Aggregates from other Application/Bounded Context" (di dalam E7)

Hubungan:
R1. Association dari E6 ke E2
R2. Aggregation dari E4 ke E6
R3. Aggregation dari E4 ke E3
R4. Aggregation dari E4 ke E5
R5. Association dari E4 ke E2
R6. Composition dari E2 ke E5
