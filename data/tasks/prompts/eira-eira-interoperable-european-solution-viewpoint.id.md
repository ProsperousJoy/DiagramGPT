Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 13 elemen dan 11 hubungan.
Judul: Interoperable European Solution viewpoint

Elemen:
E1. Container "Organisational view"
E2. BusinessObject "Shared Governance Framework" (di dalam E1)
E3. Container "Technical view"
E4. Container "Legal view"
E5. ApplicationComponent "Interoperable Digital Solution" (di dalam E3)
E6. BusinessObject "Shared Legal Framework" (di dalam E4)
E7. ApplicationInterface "Machine to Machine Interface" (di dalam E5)
E8. ApplicationInterface "Human Interface" (di dalam E5)
E9. Container "Semantic view"
E10. ApplicationService "Digital Solution Service" (di dalam E5)
E11. DataObject "Shared Knowledge Base" (di dalam E9)
E12. ApplicationComponent "Digital Solution Component" (di dalam E5)
E13. ApplicationComponent "Shared Platform" (di dalam E3)

Hubungan:
R1. Composition dari E5 ke E13
R2. Assignment dari E8 ke E10
R3. Assignment dari E7 ke E10
R4. Realization dari E12 ke E10
R5. Association dari E6 ke E11
R6. Association dari E6 ke E2
R7. Association dengan isDirected=true dari E6 ke E5 "Regulates"
R8. Association dengan isDirected=true dari E6 ke E13 "Regulates"
R9. Association dari E2 ke E5
R10. Association dari E2 ke E13
R11. Association dari E11 ke E10
