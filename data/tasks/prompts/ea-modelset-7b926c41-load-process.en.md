Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 16 elements and 17 relationships.
Title: Load Process

Elements:
E1. ApplicationProcess "Load Assets"
E2. DataObject "Assets"
E3. ApplicationProcess "Process Gap"
E4. DataObject "Gap"
E5. ApplicationEvent "Model Uploaded"
E6. ApplicationProcess "Receive Model"
E7. ApplicationProcess "Translate File"
E8. ApplicationEvent "Model Loaded"
E9. ApplicationProcess "Prepare for Analysis"
E10. AndJunction "Junction"
E11. AndJunction "Junction"
E12. DataObject "Aktect Model (ModelSeed)"
E13. DataObject "Graph Model"
E14. ApplicationProcess "Generate Landscape"
E15. DataObject "Landscape"
E16. DataObject "Views" (inside E15)

Relationships:
R1. Triggering from E6 to E7
R2. Triggering from E5 to E6
R3. Access with accessType=Write from E7 to E12
R4. Triggering from E7 to E11
R5. Access with accessType=Write from E14 to E15
R6. Triggering from E14 to E10
R7. Access with accessType=Write from E9 to E13
R8. Triggering from E9 to E10
R9. Access with accessType=Write from E1 to E2
R10. Triggering from E1 to E10
R11. Triggering from E11 to E9
R12. Triggering from E11 to E14
R13. Triggering from E11 to E3
R14. Triggering from E11 to E1
R15. Access with accessType=Write from E3 to E4
R16. Triggering from E3 to E10
R17. Triggering from E10 to E8
