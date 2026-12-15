Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 17 hubungan.
Judul: Load Process

Elemen:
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
E16. DataObject "Views" (di dalam E15)

Hubungan:
R1. Triggering dari E6 ke E7
R2. Triggering dari E5 ke E6
R3. Access dengan accessType=Write dari E7 ke E12
R4. Triggering dari E7 ke E11
R5. Access dengan accessType=Write dari E14 ke E15
R6. Triggering dari E14 ke E10
R7. Access dengan accessType=Write dari E9 ke E13
R8. Triggering dari E9 ke E10
R9. Access dengan accessType=Write dari E1 ke E2
R10. Triggering dari E1 ke E10
R11. Triggering dari E11 ke E9
R12. Triggering dari E11 ke E14
R13. Triggering dari E11 ke E3
R14. Triggering dari E11 ke E1
R15. Access dengan accessType=Write dari E3 ke E4
R16. Triggering dari E3 ke E10
R17. Triggering dari E10 ke E8
