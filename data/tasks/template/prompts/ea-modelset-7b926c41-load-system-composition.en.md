Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 6 relationships.
Title: Load System Composition

Elements:
E1. DataObject "Input Model"
E2. ApplicationCollaboration "Load System"
E3. ApplicationComponent "File Loader" (inside E2)
E4. ApplicationComponent "Analysis Loader" (inside E2)
E5. ApplicationComponent "Library Loader" (inside E2)
E6. ApplicationComponent "Model Loader" (inside E2)
E7. DataObject "Aktect Model (ModelSeed)"
E8. DataObject "Graph Model"
E9. DataObject "Landscape"
E10. DataObject "Assets"
E11. DataObject "Gap"
E12. DataObject "Views" (inside E9)

Relationships:
R1. Access with accessType=Write from E4 to E8
R2. Access with accessType=Read from E3 to E1
R3. Access with accessType=Write from E3 to E7
R4. Access with accessType=Write from E5 to E9
R5. Access with accessType=Write from E6 to E11
R6. Access with accessType=Write from E6 to E10
