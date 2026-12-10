Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 5 elements and 4 relationships.
Title: KV06 Registreren en delen van loggegevens view

Elements:
E1. ApplicationService "Delen loggegevens"
E2. ApplicationService "Configureren van loggingbronnen"
E3. ApplicationService "Registreren loggegevens"
E4. ApplicationService "Registreren en delen van AVG logging"
E5. ApplicationComponent "Verwerkingenloggingcomponent"

Relationships:
R1. Aggregation from E4 to E2
R2. Aggregation from E4 to E3
R3. Aggregation from E4 to E1
R4. Realization from E5 to E4
