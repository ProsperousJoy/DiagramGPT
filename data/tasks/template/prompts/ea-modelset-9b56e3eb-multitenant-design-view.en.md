Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 7 elements and 6 relationships.
Title: MultiTenant Design View

Elements:
E1. DataObject "tenant"
E2. DataObject "boolean_gate"
E3. DataObject "subscription"
E4. DataObject "configuration"
E5. DataObject "gate"
E6. DataObject "group_gate"
E7. DataObject "feature"

Relationships:
R1. Composition from E3 to E1
R2. Composition from E3 to E7
R3. Composition from E3 to E5
R4. Composition from E4 to E3
R5. Specialization from E6 to E5
R6. Specialization from E2 to E5
