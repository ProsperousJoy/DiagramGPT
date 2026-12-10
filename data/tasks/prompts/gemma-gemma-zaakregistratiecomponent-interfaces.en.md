Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 10 relationships.
Title: Zaakregistratiecomponent interfaces

Elements:
E1. Container "Realisatie-relaties voor SWC. Overbodig zodra de GEMMA wiki import deze kan afleiden uit de interface relaties."
E2. Constraint "Zaken API-standaard" (inside E1)
E3. Constraint "Besluiten API-standaard" (inside E1)
E4. ApplicationInterface "Zaken API"
E5. ApplicationInterface "Besluiten API"
E6. ApplicationComponent "Zaakregistratiecomponent"
E7. Constraint "Catalogi API-standaard" (inside E1)
E8. Constraint "Autorisaties API-standaard" (inside E1)
E9. ApplicationInterface "Catalogi API"
E10. ApplicationInterface "Notificaties API (aanbieden, routeren, abonneren)"
E11. Constraint "Notificaties API-standaard (aanbieden, routeren, abonneren)" (inside E1)
E12. ApplicationInterface "Autorisaties API"

Relationships:
R1. Realization from E6 to E3 "Verplicht"
R2. Realization from E6 to E8 "Aanbevolen"
R3. Realization from E6 to E7 "Verplicht"
R4. Realization from E6 to E2 "Verplicht"
R5. Realization from E6 to E11 "Aanbevolen"
R6. Composition from E6 to E5 "Verplicht"
R7. Composition from E6 to E4 "Verplicht"
R8. Serving from E9 to E6 "Verplicht"
R9. Serving from E12 to E6 "Aanbevolen"
R10. Serving from E10 to E6 "Aanbevolen"
