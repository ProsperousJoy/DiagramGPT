Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 13 elemen dan 21 hubungan.
Judul: LV04 LV-BAG view

Elemen:
E1. BusinessService "Beschikbaarstellen adressen"
E2. ApplicationComponent "LV-BAG - Basisregistratie Adressen en Gebouwen"
E3. ApplicationService "Bijhouding BAG"
E4. ApplicationService "Bestandslevering BAG"
E5. ApplicationService "Raadplegen BAG"
E6. Constraint "BAG LV koppelvlak"
E7. Constraint "BAG Extract"
E8. Constraint "BAG Compact"
E9. Constraint "BAG Grondslagen Catalogus"
E10. Constraint "BAG Bevragen"
E11. ApplicationComponent "WOZ-taxatiecomponent"
E12. ApplicationComponent "WOZ-beheercomponent"
E13. ApplicationComponent "BAG-beheercomponent"

Hubungan:
R1. Realization dari E5 ke E9
R2. Realization dari E5 ke E10
R3. Realization dari E2 ke E5
R4. Realization dari E2 ke E1
R5. Realization dari E2 ke E4
R6. Realization dari E2 ke E3
R7. Realization dari E4 ke E7
R8. Realization dari E4 ke E8
R9. Realization dari E4 ke E9
R10. Realization dari E3 ke E6
R11. Realization dari E3 ke E9
R12. Realization dari E12 ke E10 "Aanbevolen"
R13. Realization dari E12 ke E8 "Aanbevolen"
R14. Realization dari E12 ke E7 "Aanbevolen"
R15. Realization dari E13 ke E9 "Verplicht"
R16. Realization dari E13 ke E6 "Verplicht"
R17. Realization dari E13 ke E7 "Aanbevolen"
R18. Realization dari E13 ke E10 "Aanbevolen"
R19. Realization dari E11 ke E10 "Aanbevolen"
R20. Realization dari E11 ke E7 "Aanbevolen"
R21. Realization dari E11 ke E8 "Aanbevolen"
