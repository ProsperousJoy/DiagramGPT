Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 10 elements and 10 relationships.
Title: LV09 Suwi view

Elements:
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

Relationships:
R1. Realization from E5 to E9
R2. Serving from E5 to E4
R3. Realization from E3 to E1
R4. Realization from E3 to E5
R5. Realization from E6 to E9
R6. Realization from E4 to E6
R7. Realization from E4 to E2
R8. Realization from E10 to E9 "Verplicht"
R9. Realization from E10 to E8 "Verplicht"
R10. Realization from E10 to E7 "Aanbevolen"
