Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 10 elemen dan 10 hubungan.
Judul: LV09 Suwi view

Elemen:
E1. BusinessService "Beschibaarstellen lonen, arbeids en uitkeringsverhoudingensgegvevens"
E2. BusinessService "Beschikbaarstellen Digitaal Klant Dossier (DKD)"
E3. ApplicationComponent "Polisadministratie (doorontwikkeling naar BLAU opgeschort)"
E4. ApplicationComponent "DKD - Digitaal Klant Dossier (Suwinet)"
E5. ApplicationService "Raadpleging polisgegevens"
E6. ApplicationService "Raadplegen Digitaal Klant Dossier (DKD)"
E7. Constraint "SGR"
E8. Constraint "SuwiML transactiestandaard"
E9. Constraint "SuwiML berichtstandaard"
E10. ApplicationComponent "Inkomenscomponent"

Hubungan:
R1. Realization dari E5 ke E9
R2. Serving dari E5 ke E4
R3. Realization dari E3 ke E1
R4. Realization dari E3 ke E5
R5. Realization dari E6 ke E9
R6. Realization dari E4 ke E6
R7. Realization dari E4 ke E2
R8. Realization dari E10 ke E9 "Verplicht"
R9. Realization dari E10 ke E8 "Verplicht"
R10. Realization dari E10 ke E7 "Aanbevolen"
