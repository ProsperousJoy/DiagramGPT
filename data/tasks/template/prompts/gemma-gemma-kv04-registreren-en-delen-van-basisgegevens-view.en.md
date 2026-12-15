Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 4 elements and 3 relationships.
Title: KV04 Registreren en delen van basisgegevens view

Elements:
E1. ApplicationService "Registreren van basisgegevens"
E2. ApplicationService "Delen van basisgegevens"
E3. ApplicationService "Registreren en delen van basisgegevens"
E4. ApplicationComponent "Gegevensmagazijncomponent"

Relationships:
R1. Aggregation from E3 to E2
R2. Aggregation from E3 to E1
R3. Realization from E4 to E3
