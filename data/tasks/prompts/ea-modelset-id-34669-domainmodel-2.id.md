Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 16 hubungan.
Judul: DomainModel

Elemen:
E1. Grouping "Grade BC"
E2. BusinessObject "Tenant"
E3. BusinessObject "Competence" (di dalam E1)
E4. BusinessObject "Artifact" (di dalam E1)
E5. BusinessObject "Specialist" (di dalam E1)
E6. BusinessObject "Member"
E7. BusinessObject "Endorsement" (di dalam E1)
E8. BusinessObject "Assignment" (di dalam E1)
E9. BusinessObject "Recognizer" (di dalam E1)
E10. Container "LEGEND"
E11. Label (tanpa label) (di dalam E10)
E12. Label "Aggregates from this Application/Bounded Context" (di dalam E10)
E13. Label (tanpa label) (di dalam E10)
E14. Label "Aggregates from other Application/Bounded Context" (di dalam E10)

Hubungan:
R1. Aggregation dari E4 ke E5 "authors (has many)"
R2. Aggregation dari E4 ke E5 "creartedBy (has one)"
R3. Association dari E4 ke E2
R4. Aggregation dari E7 ke E4 "has one"
R5. Aggregation dari E7 ke E9 "recognizer (has one)"
R6. Association dari E7 ke E2
R7. Composition dari E5 ke E8 "has many"
R8. Composition dari E5 ke E7 "received_endorsements (has many)"
R9. Association dari E5 ke E6
R10. Association dari E5 ke E2
R11. Association dari E8 ke E2
R12. Aggregation dari E3 ke E4
R13. Aggregation dari E3 ke E5 "owner (has one)"
R14. Association dari E3 ke E2
R15. Association dari E9 ke E6
R16. Association dari E9 ke E2
