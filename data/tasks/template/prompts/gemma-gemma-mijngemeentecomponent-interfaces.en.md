Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 10 relationships.
Title: Mijngemeentecomponent interfaces

Elements:
E1. Container "Realisatie-relaties voor SWC. Overbodig zodra de GEMMA wiki import deze kan afleiden uit de interface relaties."
E2. ApplicationComponent "Mijngemeentecomponent"
E3. ApplicationInterface "Documenten API"
E4. ApplicationInterface "Zaken API"
E5. ApplicationInterface "Autorisaties API"
E6. Constraint "Documenten API-standaard" (inside E1)
E7. Constraint "Zaken API-standaard" (inside E1)
E8. Constraint "Autorisaties API-standaard" (inside E1)
E9. Constraint "Besluiten API-standaard" (inside E1)
E10. Constraint "Notificaties API-standaard (ontvangen)" (inside E1)
E11. ApplicationInterface "Besluiten API"
E12. ApplicationInterface "Notificaties API (ontvangen)"

Relationships:
R1. Realization from E2 to E9 "Verplicht"
R2. Realization from E2 to E6 "Verplicht"
R3. Realization from E2 to E7 "Verplicht"
R4. Realization from E2 to E8 "Aanbevolen"
R5. Realization from E2 to E10 "Aanbevolen"
R6. Serving from E11 to E2 "Verplicht"
R7. Serving from E12 to E2 "Aanbevolen"
R8. Serving from E5 to E2 "Aanbevolen"
R9. Serving from E3 to E2 "Verplicht"
R10. Serving from E4 to E2 "Verplicht"
