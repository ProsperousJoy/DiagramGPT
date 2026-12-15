Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 6 hubungan.
Judul: Load System Composition

Elemen:
E1. DataObject "Input Model"
E2. ApplicationCollaboration "Load System"
E3. ApplicationComponent "File Loader" (di dalam E2)
E4. ApplicationComponent "Analysis Loader" (di dalam E2)
E5. ApplicationComponent "Library Loader" (di dalam E2)
E6. ApplicationComponent "Model Loader" (di dalam E2)
E7. DataObject "Aktect Model (ModelSeed)"
E8. DataObject "Graph Model"
E9. DataObject "Landscape"
E10. DataObject "Assets"
E11. DataObject "Gap"
E12. DataObject "Views" (di dalam E9)

Hubungan:
R1. Access dengan accessType=Write dari E4 ke E8
R2. Access dengan accessType=Read dari E3 ke E1
R3. Access dengan accessType=Write dari E3 ke E7
R4. Access dengan accessType=Write dari E5 ke E9
R5. Access dengan accessType=Write dari E6 ke E11
R6. Access dengan accessType=Write dari E6 ke E10
