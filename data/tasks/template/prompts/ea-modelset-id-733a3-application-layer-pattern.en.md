Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 8 elements and 7 relationships.
Title: Application_Layer_Pattern

Elements:
E1. Label (no label)
E2. ApplicationService "Application Service"
E3. Label "Updated: 2021-04-28"
E4. DataObject "Data Object"
E5. ApplicationFunction "Application Function"
E6. ApplicationInterface "Application Interface"
E7. Label "Phase 1: Application Component, Application Function, Application Interface Phase 2: add Data Object Phase 3: add Application Service Phase 4: more other Application Layer notation"
E8. ApplicationComponent "Application Component 1"

Relationships:
R1. Assignment from E8 to E5
R2. Composition from E8 to E6
R3. Realization from E5 to E2
R4. Access with accessType=Write from E5 to E4
R5. Serving from E6 to E8
R6. Serving from E2 to E5
R7. Access with accessType=Write from E2 to E4
