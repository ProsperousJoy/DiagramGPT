Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 13 elements and 15 relationships.
Title: LV12 KNOOP- Gegevensknooppunt voor (Basis)registraties

Elements:
E1. BusinessService "Faciliteren gebruik (Basis) registraties via berichtenverkeer en webservices"
E2. Grouping "Sectorale interconnectiviteit"
E3. ApplicationService "Bevragen basisregistratiegegevens" (inside E2)
E4. ApplicationComponent "KNOOP- Gegevensknooppunt voor (Basis)registraties" (inside E2)
E5. Constraint "StUF BG"
E6. ApplicationService "Melden basisregistratie gebeurtenissen" (inside E2)
E7. ApplicationService "Ontvangen WOZ gegevens" (inside E2)
E8. ApplicationComponent "WOZ-taxatiecomponent"
E9. Constraint "StUF tax"
E10. ApplicationComponent "WOZ-beheercomponent"
E11. ApplicationComponent "Gegevensmagazijncomponent"
E12. Constraint "StUF HR"
E13. ApplicationComponent "Bedrijven- en instellingen-registratiecomponent"

Relationships:
R1. Realization from E4 to E7
R2. Realization from E4 to E3
R3. Realization from E4 to E6
R4. Serving from E4 to E1
R5. Realization from E7 to E9
R6. Realization from E3 to E5
R7. Realization from E6 to E5
R8. Realization from E10 to E5 "Aanbevolen"
R9. Realization from E10 to E9 "Aanbevolen"
R10. Realization from E11 to E5 "Verplicht"
R11. Realization from E11 to E12 "Aanbevolen"
R12. Realization from E13 to E5 "Verplicht"
R13. Realization from E13 to E12 "Aanbevolen"
R14. Realization from E8 to E5 "Aanbevolen"
R15. Realization from E8 to E9 "Aanbevolen"
