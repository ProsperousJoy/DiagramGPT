Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 6 elements and 5 relationships.
Title: CRM behavior_new_2

Elements:
E1. ApplicationService "Customer credit analysis service"
E2. ApplicationComponent "CRM system"
E3. ApplicationInteraction "Assess customer risk"
E4. ApplicationComponent "Financial application HQ"
E5. ApplicationComponent "Customer data component"
E6. ApplicationCollaboration "Customer risk assessment"

Relationships:
R1. Association from E5 to E6
R2. Realization from E3 to E1
R3. Assignment from E6 to E3
R4. Association from E6 to E4
R5. Composition from E2 to E5
