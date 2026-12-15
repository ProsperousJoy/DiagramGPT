Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 13 elements and 11 relationships.
Title: Interoperable European Solution viewpoint

Elements:
E1. Container "Organisational view"
E2. BusinessObject "Shared Governance Framework" (inside E1)
E3. Container "Technical view"
E4. Container "Legal view"
E5. ApplicationComponent "Interoperable Digital Solution" (inside E3)
E6. BusinessObject "Shared Legal Framework" (inside E4)
E7. ApplicationInterface "Machine to Machine Interface" (inside E5)
E8. ApplicationInterface "Human Interface" (inside E5)
E9. Container "Semantic view"
E10. ApplicationService "Digital Solution Service" (inside E5)
E11. DataObject "Shared Knowledge Base" (inside E9)
E12. ApplicationComponent "Digital Solution Component" (inside E5)
E13. ApplicationComponent "Shared Platform" (inside E3)

Relationships:
R1. Composition from E5 to E13
R2. Assignment from E8 to E10
R3. Assignment from E7 to E10
R4. Realization from E12 to E10
R5. Association from E6 to E11
R6. Association from E6 to E2
R7. Association with isDirected=true from E6 to E5 "Regulates"
R8. Association with isDirected=true from E6 to E13 "Regulates"
R9. Association from E2 to E5
R10. Association from E2 to E13
R11. Association from E11 to E10
