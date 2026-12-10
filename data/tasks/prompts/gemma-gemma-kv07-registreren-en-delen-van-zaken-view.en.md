Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 7 elements and 5 relationships.
Title: KV07 Registreren en delen van zaken view

Elements:
E1. ApplicationService "Aanmaken, delen, verwijderen en wijzigen van zaken"
E2. ApplicationService "Genereren unieke zaakaanduidingen"
E3. ApplicationService "Automatisch configureren van zaken"
E4. ApplicationService "Registreren en delen van zaken"
E5. ApplicationService "Registreren en delen van zaaktypen"
E6. ApplicationComponent "Zaakregistratiecomponent"
E7. ApplicationComponent "Zaaktypecataloguscomponent"

Relationships:
R1. Aggregation from E4 to E3
R2. Aggregation from E4 to E2
R3. Aggregation from E4 to E1
R4. Realization from E7 to E5
R5. Realization from E6 to E4
