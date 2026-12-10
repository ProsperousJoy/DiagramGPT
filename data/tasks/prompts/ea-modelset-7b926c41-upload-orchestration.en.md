Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 15 elements and 14 relationships.
Title: Upload Orchestration

Elements:
E1. ApplicationComponent "Model Service"
E2. ApplicationService "Record Model"
E3. ApplicationService "Update Model"
E4. ApplicationProcess "Generate Empty Model"
E5. ApplicationCollaboration "Load System"
E6. ApplicationComponent "Upload Service"
E7. ApplicationComponent "File Loader" (inside E5)
E8. ApplicationProcess "Receive Model" (inside E6)
E9. ApplicationEvent "MODEL_RECEIVED"
E10. ApplicationProcess "Translate File" (inside E7)
E11. ApplicationEvent "MODEL_TRANSLATED"
E12. TechnologyService "Message Bus"
E13. Artifact "Uploaded File"
E14. Node "Bucket"
E15. SystemSoftware "Kafka Server"

Relationships:
R1. Triggering from E10 to E11
R2. Composition from E8 to E4
R3. Triggering from E8 to E9
R4. Serving from E2 to E4
R5. Realization from E1 to E2
R6. Realization from E1 to E3
R7. Realization from E15 to E12
R8. Serving from E12 to E10
R9. Serving from E12 to E8
R10. Triggering from E9 to E10
R11. Serving from E3 to E10
R12. Assignment from E14 to E13
R13. Serving from E13 to E8
R14. Serving from E13 to E10
