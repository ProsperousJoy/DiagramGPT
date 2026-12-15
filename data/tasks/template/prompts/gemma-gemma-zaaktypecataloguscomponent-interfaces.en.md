Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 10 elements and 8 relationships.
Title: Zaaktypecataloguscomponent interfaces

Elements:
E1. Container "Realisatie-relaties voor SWC. Overbodig zodra de GEMMA wiki import deze kan afleiden uit de interface relaties."
E2. Constraint "Catalogi API-standaard" (inside E1)
E3. ApplicationInterface "Catalogi API"
E4. ApplicationComponent "Zaaktypecataloguscomponent"
E5. Constraint "Autorisaties API-standaard" (inside E1)
E6. Constraint "Notificaties API-standaard (aanbieden, routeren, abonneren)" (inside E1)
E7. ApplicationInterface "Autorisaties API"
E8. ApplicationInterface "Notificaties API (aanbieden, routeren, abonneren)"
E9. Constraint "Referentielijsten en Selectielijst API-standaard" (inside E1)
E10. ApplicationInterface "Referentielijsten en Selectielijst API"

Relationships:
R1. Realization from E4 to E6 "Aanbevolen"
R2. Realization from E4 to E5 "Aanbevolen"
R3. Realization from E4 to E2 "Verplicht"
R4. Composition from E4 to E3 "Verplicht"
R5. Realization from E4 to E9 "Verplicht"
R6. Serving from E7 to E4 "Aanbevolen"
R7. Serving from E8 to E4 "Aanbevolen"
R8. Serving from E10 to E4 "Verplicht"
