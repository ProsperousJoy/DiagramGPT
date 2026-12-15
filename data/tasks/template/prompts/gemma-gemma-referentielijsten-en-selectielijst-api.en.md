Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 4 elements and 3 relationships.
Title: Referentielijsten en Selectielijst API

Elements:
E1. ApplicationComponent "Zaaktypecataloguscomponent"
E2. ApplicationInterface "Referentielijsten en Selectielijst API"
E3. Constraint "Referentielijsten en Selectielijst API-standaard"
E4. ApplicationService "Zaakgericht werken"

Relationships:
R1. Serving from E2 to E1 "Verplicht"
R2. Realization from E2 to E3
R3. Assignment from E2 to E4
