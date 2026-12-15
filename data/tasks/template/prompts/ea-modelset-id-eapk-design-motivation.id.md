Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 11 hubungan.
Judul: Design Motivation

Elemen:
E1. Container "John Notes"
E2. Stakeholder "CIO"
E3. Label "Drivers that could be used by system designers and developers" (di dalam E1)
E4. Driver "Compliance to Directive"
E5. Stakeholder "Developers"
E6. Stakeholder "Architecture Review Board"
E7. Assessment "Broken Interfaces"
E8. Goal "Developer Engagement"
E9. Outcome "Interface X has been embraced by developers"
E10. Principle "D.2.2.1.1 Design with users"
E11. Principle "D.2.2.1.1.1 Working with the developers who are expected to consume your API to ensure the interface specification meets their needs and addresses any constraints or limitations they may have" (di dalam E10)
E12. Label "Not convice you would need to define requirements and constraints. ...could bve to much detail" (di dalam E1)
E13. Requirement "Collect Developer feedback"
E14. Constraint "Must meet industry standards and best practices"

Hubungan:
R1. Realization dari E13 ke E11
R2. Realization dari E11 ke E8
R3. Realization dari E11 ke E9
R4. Realization dari E9 ke E8
R5. Association dari E8 ke E7
R6. Association dari E4 ke E8
R7. Association dari E4 ke E2
R8. Association dari E4 ke E6
R9. Association dari E4 ke E5
R10. Association dari E7 ke E4
R11. Specialization dari E14 ke E13
