Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 11 elements and 9 relationships.
Title: Generated View for Technology Interaction

Elements:
E1. SystemSoftware "System Layer"
E2. TechnologyInterface "API"
E3. TechnologyInteraction "Technology Interaction" (inside E1)
E4. TechnologyService "Core Service" (inside E3)
E5. TechnologyService "Platform Capacity Service" (inside E3)
E6. ApplicationComponent "Portal Application"
E7. TechnologyInterface "ABI"
E8. Artifact "Primitive Artifact"
E9. DataObject "Primitive Data Object"
E10. DataObject "Contract Data Object"
E11. Artifact "Contract Artifact"

Relationships:
R1. Serving from E2 to E6
R2. Access with accessType=Write from E7 to E8
R3. Access with accessType=Write from E7 to E11
R4. Serving from E7 to E3
R5. Association from E11 to E10
R6. Association from E8 to E9
R7. Realization from E1 to E2
R8. Serving from E5 to E6
R9. Access with accessType=Write from E6 to E9
