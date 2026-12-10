Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 6 elements and 6 relationships.
Title: Documentbeheer- en registratiecomponent interfaces

Elements:
E1. ApplicationComponent "Documentbeheercomponent"
E2. ApplicationInterface "Documenten API"
E3. ApplicationInterface "Notificaties API (ontvangen)"
E4. ApplicationComponent "Documentregistratiecomponent"
E5. ApplicationInterface "Notificaties API (aanbieden, routeren, abonneren)"
E6. ApplicationInterface "Autorisaties API"

Relationships:
R1. Composition from E4 to E2 "Verplicht"
R2. Serving from E6 to E1 "Aanbevolen"
R3. Serving from E6 to E4 "Aanbevolen"
R4. Serving from E2 to E1 "Verplicht"
R5. Serving from E5 to E4 "Aanbevolen"
R6. Serving from E3 to E1 "Aanbevolen"
