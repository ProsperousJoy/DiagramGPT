Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 8 elements and 6 relationships.
Title: Notificatierouteringcomponent interfaces

Elements:
E1. Container "Realisatie-relaties voor SWC. Overbodig zodra de GEMMA wiki import deze kan afleiden uit de interface relaties."
E2. Constraint "Notificaties API-standaard (aanbieden, routeren, abonneren)" (inside E1)
E3. Constraint "Notificaties API-standaard (ontvangen)" (inside E1)
E4. ApplicationInterface "Notificaties API (aanbieden, routeren, abonneren)"
E5. ApplicationInterface "Notificaties API (ontvangen)"
E6. ApplicationComponent "Notificatierouteringcomponent"
E7. ApplicationInterface "Autorisaties API"
E8. Constraint "Autorisaties API-standaard" (inside E1)

Relationships:
R1. Realization from E6 to E2 "Verplicht"
R2. Realization from E6 to E8 "Aanbevolen"
R3. Composition from E6 to E4 "Verplicht"
R4. Realization from E6 to E3 "Verplicht"
R5. Composition from E6 to E5 "Verplicht"
R6. Serving from E7 to E6 "Aanbevolen"
