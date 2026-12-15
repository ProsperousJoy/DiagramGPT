Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 6 elements and 6 relationships.
Title: CRM behavior_new_1

Elements:
E1. ApplicationService "Contract creation service"
E2. ApplicationInteraction "Create customer contract"
E3. ApplicationComponent "Customer data component"
E4. ApplicationComponent "Contracts component"
E5. ApplicationCollaboration "Customer contract"
E6. ApplicationComponent "CRM system"

Relationships:
R1. Realization from E2 to E1
R2. Assignment from E5 to E2
R3. Association from E3 to E5
R4. Composition from E6 to E3
R5. Composition from E6 to E4
R6. Association from E4 to E5
