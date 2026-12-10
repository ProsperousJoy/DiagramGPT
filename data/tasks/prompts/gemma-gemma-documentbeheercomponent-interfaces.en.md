Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 8 elements and 6 relationships.
Title: Documentbeheercomponent interfaces

Elements:
E1. Container "Realisatie-relaties voor SWC. Overbodig zodra de GEMMA wiki import deze kan afleiden uit de interface relaties."
E2. ApplicationComponent "Documentbeheercomponent"
E3. Constraint "Documenten API-standaard" (inside E1)
E4. Constraint "Autorisaties API-standaard" (inside E1)
E5. ApplicationInterface "Documenten API"
E6. ApplicationInterface "Notificaties API (ontvangen)"
E7. Constraint "Notificaties API-standaard (ontvangen)" (inside E1)
E8. ApplicationInterface "Autorisaties API"

Relationships:
R1. Realization from E2 to E3 "Verplicht"
R2. Realization from E2 to E7 "Aanbevolen"
R3. Realization from E2 to E4 "Aanbevolen"
R4. Serving from E8 to E2 "Aanbevolen"
R5. Serving from E5 to E2 "Verplicht"
R6. Serving from E6 to E2 "Aanbevolen"
