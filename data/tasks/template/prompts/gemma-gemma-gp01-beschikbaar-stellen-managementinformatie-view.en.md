Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 5 elements and 4 relationships.
Title: GP01 Beschikbaar stellen managementinformatie view

Elements:
E1. ApplicationComponent "Kernregistratiecomponent"
E2. ApplicationComponent "Specifiek zaakafhandelcomponent"
E3. ApplicationComponent "Data-warehousecomponent"
E4. ApplicationComponent "BI-component"
E5. ApplicationComponent "Gegevensmagazijncomponent"

Relationships:
R1. Flow from E1 to E3 "gegevenslevering"
R2. Flow from E2 to E3 "gegevenslevering"
R3. Flow from E5 to E3 "gegevenslevering"
R4. Flow from E4 to E3 "opvragen gegevens"
