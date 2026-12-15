Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 7 hubungan.
Judul: Bouwstandaarden in de GEMMA

Elemen:
E1. Constraint "VISI"
E2. Constraint "IFC"
E3. Constraint "NLCS"
E4. Constraint "VISI 1.2" (di dalam E1)
E5. Constraint "VISI 1.3" (di dalam E1)
E6. Constraint "IFC 2x3 TC1" (di dalam E2)
E7. Constraint "NLCS (actueel)" (di dalam E3)
E8. Constraint "IFC IFC4" (di dalam E2)
E9. Constraint "VISI 1.4" (di dalam E1)
E10. ApplicationComponent "Projectmanagementcomponent"
E11. ApplicationComponent "Vergunning- Toezicht- Handhavingcomponent"
E12. ApplicationComponent "Gebouwinstallatiecomponent"
E13. ApplicationComponent "BOR-component"
E14. ApplicationComponent "Digitaal ontwerpencomponent"

Hubungan:
R1. Realization dari E10 ke E1 "Aanbevolen"
R2. Realization dari E11 ke E1 "Aanbevolen"
R3. Realization dari E11 ke E2 "Aanbevolen"
R4. Realization dari E14 ke E2 "Aanbevolen"
R5. Realization dari E14 ke E3 "Verplicht"
R6. Realization dari E12 ke E2 "Aanbevolen"
R7. Realization dari E13 ke E2 "Aanbevolen"
