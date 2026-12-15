Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 10 elements and 8 relationships.
Title: Relatiebeheercomponent interfaces (CRM)

Elements:
E1. Container "Realisatie-relaties voor SWC. Overbodig zodra de GEMMA wiki import deze kan afleiden uit de interface relaties."
E2. ApplicationComponent "Relatiebeheercomponent (CRM)"
E3. Constraint "Zaken API-standaard" (inside E1)
E4. Constraint "Documenten API-standaard" (inside E1)
E5. ApplicationInterface "Zaken API"
E6. ApplicationInterface "Documenten API"
E7. Constraint "Besluiten API-standaard" (inside E1)
E8. Constraint "Autorisaties API-standaard" (inside E1)
E9. ApplicationInterface "Besluiten API"
E10. ApplicationInterface "Autorisaties API"

Relationships:
R1. Realization from E2 to E7 "Verplicht"
R2. Realization from E2 to E4 "Verplicht"
R3. Realization from E2 to E8 "Aanbevolen"
R4. Realization from E2 to E3 "Verplicht"
R5. Serving from E10 to E2 "Aanbevolen"
R6. Serving from E9 to E2 "Verplicht"
R7. Serving from E6 to E2 "Verplicht"
R8. Serving from E5 to E2 "Verplicht"
