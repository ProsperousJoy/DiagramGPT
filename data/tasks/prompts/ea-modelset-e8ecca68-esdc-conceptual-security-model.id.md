Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 14 hubungan.
Judul: ESDC Conceptual Security Model

Elemen:
E1. BusinessRole "Threat Agent"
E2. BusinessEvent "Threat Event"
E3. BusinessEvent "Loss Event"
E4. Assessment "Risk"
E5. Goal "Control Objective"
E6. Assessment "Vunerability"
E7. Requirement "Security Requirement"
E8. Principle "Security Principle"
E9. Resource "Asset at Risk"
E10. Requirement "Control Measure"
E11. Grouping "Implemented Control Measures"
E12. BusinessService "Implemented Control Measure" (di dalam E11)
E13. ApplicationService "Implemented Control Measure" (di dalam E11)
E14. TechnologyService "Implemented Control Measures" (di dalam E11)

Hubungan:
R1. Association dari E2 ke E6
R2. Triggering dari E2 ke E3
R3. Association dari E3 ke E6
R4. Influence dari E3 ke E4
R5. Association dari E9 ke E11
R6. Association dari E6 ke E9
R7. Association dari E5 ke E4
R8. Realization dari E7 ke E5
R9. Specialization dari E10 ke E7
R10. Realization dari E10 ke E8
R11. Realization dari E11 ke E10
R12. Influence dari E11 ke E6
R13. Triggering dari E1 ke E2
R14. Realization dari E8 ke E5
