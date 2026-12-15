Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 5 elements and 4 relationships.
Title: Scheduled Outages

Elements:
E1. DataObject "Outages"
E2. DataObject "Equipment Out of Service"
E3. DataObject "Generator Derates"
E4. DataObject "Limit Overrides"
E5. DataObject "Switching Operations"

Relationships:
R1. Composition from E2 to E1
R2. Composition from E3 to E1
R3. Composition from E4 to E1
R4. Composition from E5 to E1
