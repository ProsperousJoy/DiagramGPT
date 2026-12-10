Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 18 elements and 16 relationships.
Title: Load Orchestration

Elements:
E1. ApplicationComponent "Model Service"
E2. ApplicationService "Record Asset"
E3. ApplicationService "Record Gap"
E4. ApplicationCollaboration "Load System"
E5. ApplicationComponent "Model Loader" (inside E4)
E6. ApplicationProcess "Load Assets" (inside E5)
E7. ApplicationProcess "Process Gap" (inside E5)
E8. ApplicationEvent "MODEL_TRANSLATED"
E9. ApplicationComponent "Library Loader" (inside E4)
E10. ApplicationComponent "Analysis Loader" (inside E4)
E11. ApplicationProcess "Generate Landscape" (inside E9)
E12. ApplicationProcess "Prepare for Analysis" (inside E10)
E13. ApplicationService "Record Relationship"
E14. ApplicationService "Record Node"
E15. ApplicationService "Record Model Structure"
E16. ApplicationService "Record View"
E17. ApplicationComponent "Analysis Service"
E18. ApplicationComponent "Library Service"

Relationships:
R1. Realization from E17 to E14
R2. Realization from E17 to E13
R3. Realization from E18 to E16
R4. Realization from E18 to E15
R5. Realization from E1 to E2
R6. Realization from E1 to E3
R7. Triggering from E8 to E6
R8. Triggering from E8 to E7
R9. Triggering from E8 to E12
R10. Triggering from E8 to E11
R11. Serving from E14 to E12
R12. Serving from E13 to E12
R13. Serving from E2 to E6
R14. Serving from E3 to E7
R15. Serving from E16 to E11
R16. Serving from E15 to E11
