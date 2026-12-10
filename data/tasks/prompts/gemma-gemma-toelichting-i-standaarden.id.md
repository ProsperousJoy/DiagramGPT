Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 19 hubungan.
Judul: Toelichting i-Standaarden

Elemen:
E1. ApplicationComponent "Wmo-component"
E2. Constraint "iWmo voor gemeenten"
E3. ApplicationService "Gegevensuitwisseling Wmo"
E4. ApplicationComponent "Mijn PGB portaal"
E5. Constraint "iEb voor gemeenten"
E6. ApplicationService "Gegevensuitwisseling eigen bijdrage Wmo en Wtcg"
E7. ApplicationComponent "Inkoopcomponent"
E8. ApplicationComponent "GGK - Gemeentelijk Gegevensknooppunt"
E9. ApplicationService "Gegevensuitwisseling PGB"
E10. Constraint "iPgb voor gemeenten"
E11. ApplicationComponent "Innen eigen bijdrage Wmo en Wtcg (CAK)"
E12. ApplicationComponent "Jeugdzorgcomponent"
E13. Constraint "iJw voor gemeenten"
E14. ApplicationService "Gegevensuitwisseling jeugdhulp"

Hubungan:
R1. Flow dari E11 ke E8
R2. Realization dari E7 ke E13 "Aanbevolen"
R3. Realization dari E7 ke E2 "Aanbevolen"
R4. Realization dari E8 ke E3
R5. Realization dari E8 ke E14
R6. Realization dari E8 ke E6
R7. Flow dari E8 ke E11
R8. Realization dari E8 ke E9
R9. Flow dari E8 ke E4
R10. Realization dari E3 ke E2
R11. Realization dari E1 ke E2 "Verplicht"
R12. Realization dari E1 ke E5 "Verplicht"
R13. Realization dari E1 ke E10 "Verplicht"
R14. Realization dari E6 ke E5
R15. Realization dari E12 ke E13 "Verplicht"
R16. Realization dari E12 ke E10 "Verplicht"
R17. Realization dari E14 ke E13
R18. Realization dari E9 ke E10
R19. Flow dari E4 ke E8
