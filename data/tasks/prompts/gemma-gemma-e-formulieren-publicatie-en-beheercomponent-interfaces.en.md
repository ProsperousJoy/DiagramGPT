Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 10 relationships.
Title: E-formulieren publicatie- en beheercomponent interfaces

Elements:
E1. Container "Realisatie-relaties voor SWC. Overbodig zodra de GEMMA wiki import deze kan afleiden uit de interface relaties."
E2. ApplicationComponent "E-formulieren publicatie-en-beheercomponent"
E3. Constraint "Documenten API-standaard" (inside E1)
E4. Constraint "Zaken API-standaard" (inside E1)
E5. Constraint "Autorisaties API-standaard" (inside E1)
E6. ApplicationInterface "Documenten API"
E7. ApplicationInterface "Zaken API"
E8. ApplicationInterface "Autorisaties API"
E9. Constraint "Notificaties API-standaard (aanbieden, routeren, abonneren)" (inside E1)
E10. Constraint "Catalogi API-standaard" (inside E1)
E11. ApplicationInterface "Notificaties API (aanbieden, routeren, abonneren)"
E12. ApplicationInterface "Catalogi API"

Relationships:
R1. Realization from E2 to E5 "Aanbevolen"
R2. Realization from E2 to E4 "Verplicht"
R3. Realization from E2 to E10 "Verplicht"
R4. Realization from E2 to E9 "Aanbevolen"
R5. Realization from E2 to E3 "Verplicht"
R6. Serving from E8 to E2 "Aanbevolen"
R7. Serving from E11 to E2 "Aanbevolen"
R8. Serving from E6 to E2 "Verplicht"
R9. Serving from E7 to E2 "Verplicht"
R10. Serving from E12 to E2 "Verplicht"
