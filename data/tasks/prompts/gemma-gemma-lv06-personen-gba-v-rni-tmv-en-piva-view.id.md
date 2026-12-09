Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 17 elemen dan 19 hubungan.
Judul: LV06 Personen - GBA-V RNI TMV en PIVA view

Elemen:
E1. BusinessService "Beschikbaarstellen persoonsgegevens"
E2. BusinessService "Melden correctie bij gerede twijfel"
E3. BusinessService "Uitwisselen persoonsinformatie Nederlandse Antillen en Aruba"
E4. ApplicationComponent "GBA-V (Verstrekkingsvoorziening)"
E5. ApplicationComponent "RNI - Registratie Niet Ingezetenen"
E6. ApplicationComponent "TMV - GBA Terugmeldvoorziening"
E7. ApplicationComponent "PIVA - Persoonsinformatie-voorziening Nederlandse Antillen en Aruba"
E8. ApplicationService "Bijhouding GBA"
E9. ApplicationService "Raadplegen persoonsgegevens"
E10. ApplicationService "Bijhouding RNI"
E11. ApplicationService "Terugmelden op GBA"
E12. ApplicationService "Uitwisseling persoonsgegevens PIVA"
E13. Constraint "GBA koppelvlak"
E14. Constraint "RNI koppelvlak bijhouding"
E15. Constraint "PIVA-V koppelvlak"
E16. ApplicationComponent "Gegevensdistributiecomponent"
E17. ApplicationComponent "GBA-administratiecomponent"

Hubungan:
R1. Realization dari E10 ke E14
R2. Realization dari E5 ke E10
R3. Realization dari E5 ke E1
R4. Realization dari E5 ke E9
R5. Realization dari E9 ke E13
R6. Realization dari E4 ke E9
R7. Realization dari E4 ke E1
R8. Realization dari E4 ke E8
R9. Realization dari E11 ke E13
R10. Realization dari E6 ke E2
R11. Realization dari E6 ke E11
R12. Realization dari E17 ke E13 "Verplicht"
R13. Realization dari E17 ke E15 "Aanbevolen"
R14. Realization dari E17 ke E14 "Verplicht"
R15. Realization dari E12 ke E15
R16. Realization dari E7 ke E3
R17. Realization dari E7 ke E12
R18. Realization dari E16 ke E13 "Aanbevolen"
R19. Realization dari E8 ke E13
