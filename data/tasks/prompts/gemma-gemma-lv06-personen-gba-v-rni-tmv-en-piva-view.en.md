Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 17 elements and 19 relationships.
Title: LV06 Personen - GBA-V RNI TMV en PIVA view

Elements:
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

Relationships:
R1. Realization from E10 to E14
R2. Realization from E5 to E10
R3. Realization from E5 to E1
R4. Realization from E5 to E9
R5. Realization from E9 to E13
R6. Realization from E4 to E9
R7. Realization from E4 to E1
R8. Realization from E4 to E8
R9. Realization from E11 to E13
R10. Realization from E6 to E2
R11. Realization from E6 to E11
R12. Realization from E17 to E13 "Verplicht"
R13. Realization from E17 to E15 "Aanbevolen"
R14. Realization from E17 to E14 "Verplicht"
R15. Realization from E12 to E15
R16. Realization from E7 to E3
R17. Realization from E7 to E12
R18. Realization from E16 to E13 "Aanbevolen"
R19. Realization from E8 to E13
