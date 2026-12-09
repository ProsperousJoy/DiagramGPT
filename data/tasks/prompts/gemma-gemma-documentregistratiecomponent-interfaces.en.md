Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 8 elements and 6 relationships.
Title: Documentregistratiecomponent interfaces

Elements:
E1. Container "Realisatie-relaties voor SWC. Overbodig zodra de GEMMA wiki import deze kan afleiden uit de interface relaties."
E2. ApplicationInterface "Documenten API"
E3. Constraint "Documenten API-standaard" (inside E1)
E4. ApplicationComponent "Documentregistratiecomponent"
E5. ApplicationInterface "Autorisaties API"
E6. ApplicationInterface "Notificaties API (aanbieden, routeren, abonneren)"
E7. Constraint "Autorisaties API-standaard" (inside E1)
E8. Constraint "Notificaties API-standaard (aanbieden, routeren, abonneren)" (inside E1)

Relationships:
R1. Realization from E4 to E8 "Aanbevolen"
R2. Realization from E4 to E3 "Verplicht"
R3. Realization from E4 to E7 "Aanbevolen"
R4. Composition from E4 to E2 "Verplicht"
R5. Serving from E5 to E4 "Aanbevolen"
R6. Serving from E6 to E4 "Aanbevolen"
