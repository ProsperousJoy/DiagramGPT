Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 15 elemen dan 14 hubungan.
Judul: Upload Orchestration

Elemen:
E1. ApplicationComponent "Model Service"
E2. ApplicationService "Record Model"
E3. ApplicationService "Update Model"
E4. ApplicationProcess "Generate Empty Model"
E5. ApplicationCollaboration "Load System"
E6. ApplicationComponent "Upload Service"
E7. ApplicationComponent "File Loader" (di dalam E5)
E8. ApplicationProcess "Receive Model" (di dalam E6)
E9. ApplicationEvent "MODEL_RECEIVED"
E10. ApplicationProcess "Translate File" (di dalam E7)
E11. ApplicationEvent "MODEL_TRANSLATED"
E12. TechnologyService "Message Bus"
E13. Artifact "Uploaded File"
E14. Node "Bucket"
E15. SystemSoftware "Kafka Server"

Hubungan:
R1. Triggering dari E10 ke E11
R2. Composition dari E8 ke E4
R3. Triggering dari E8 ke E9
R4. Serving dari E2 ke E4
R5. Realization dari E1 ke E2
R6. Realization dari E1 ke E3
R7. Realization dari E15 ke E12
R8. Serving dari E12 ke E10
R9. Serving dari E12 ke E8
R10. Triggering dari E9 ke E10
R11. Serving dari E3 ke E10
R12. Assignment dari E14 ke E13
R13. Serving dari E13 ke E8
R14. Serving dari E13 ke E10
