Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 21 elemen dan 12 hubungan.
Judul: 07 Value Stream - Design Pattern

Elemen:
E1. Label "Value Stream - Design Pattern"
E2. Value "Value 1"
E3. Value "Value 2"
E4. Value "Value 3"
E5. Stakeholder "Stakeholder"
E6. ValueStream "Value Stream"
E7. ValueStream "Value Stage 1" (di dalam E6)
E8. ValueStream "Value Stage 2" (di dalam E6)
E9. ValueStream "Value Stage 3" (di dalam E6)
E10. Requirement "Demand (Requirement)"
E11. Outcome "Outcome"
E12. Capability "Capability Area 1"
E13. Capability "Capability Area 2"
E14. Capability "Capability Area 3"
E15. Capability "Capability 1.1" (di dalam E12)
E16. Capability "Capability 2.1" (di dalam E13)
E17. Capability "Capability 3.1" (di dalam E14)
E18. Capability "Capability 1.2" (di dalam E12)
E19. Capability "Capability 2.2" (di dalam E13)
E20. Capability "Capability 3.2" (di dalam E14)
E21. Label "Updated at 2021/04/12"

Hubungan:
R1. Flow dari E7 ke E8
R2. Flow dari E8 ke E9
R3. Influence dari E9 ke E11
R4. Association dengan isDirected=true dari E10 ke E6
R5. Association dari E2 ke R1
R6. Association dari E3 ke R2
R7. Association dari E4 ke R3
R8. Association dari E4 ke E5
R9. Association dari E5 ke E11
R10. Serving dari E12 ke E7
R11. Serving dari E13 ke E8
R12. Serving dari E14 ke E9
