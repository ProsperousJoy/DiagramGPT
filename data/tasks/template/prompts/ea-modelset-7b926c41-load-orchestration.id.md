Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 18 elemen dan 16 hubungan.
Judul: Load Orchestration

Elemen:
E1. ApplicationComponent "Model Service"
E2. ApplicationService "Record Asset"
E3. ApplicationService "Record Gap"
E4. ApplicationCollaboration "Load System"
E5. ApplicationComponent "Model Loader" (di dalam E4)
E6. ApplicationProcess "Load Assets" (di dalam E5)
E7. ApplicationProcess "Process Gap" (di dalam E5)
E8. ApplicationEvent "MODEL_TRANSLATED"
E9. ApplicationComponent "Library Loader" (di dalam E4)
E10. ApplicationComponent "Analysis Loader" (di dalam E4)
E11. ApplicationProcess "Generate Landscape" (di dalam E9)
E12. ApplicationProcess "Prepare for Analysis" (di dalam E10)
E13. ApplicationService "Record Relationship"
E14. ApplicationService "Record Node"
E15. ApplicationService "Record Model Structure"
E16. ApplicationService "Record View"
E17. ApplicationComponent "Analysis Service"
E18. ApplicationComponent "Library Service"

Hubungan:
R1. Realization dari E17 ke E14
R2. Realization dari E17 ke E13
R3. Realization dari E18 ke E16
R4. Realization dari E18 ke E15
R5. Realization dari E1 ke E2
R6. Realization dari E1 ke E3
R7. Triggering dari E8 ke E6
R8. Triggering dari E8 ke E7
R9. Triggering dari E8 ke E12
R10. Triggering dari E8 ke E11
R11. Serving dari E14 ke E12
R12. Serving dari E13 ke E12
R13. Serving dari E2 ke E6
R14. Serving dari E3 ke E7
R15. Serving dari E16 ke E11
R16. Serving dari E15 ke E11
