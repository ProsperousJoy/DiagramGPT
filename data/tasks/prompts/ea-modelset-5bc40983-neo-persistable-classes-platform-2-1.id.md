Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 8 hubungan.
Judul: NEO Persistable Classes Platform 2.1

Elemen:
E1. Container "NPC Workbench (Visual Studio)"
E2. Container "Off-Chain App"
E3. ApplicationComponent "Client Project [ASP.NET, WinForms, WPF, Xamarin (Android, iOS), Console App]"
E4. ApplicationComponent "Model Project" (di dalam E1)
E5. DataObject "Reusable Entity Models" (di dalam E4)
E6. DataObject "Resuable Entity Custom Methods" (di dalam E4)
E7. ApplicationComponent "Driver Project"
E8. DataObject "Contract Driver Classes" (di dalam E7)
E9. Container "On-Chain Smart Contract"
E10. ApplicationComponent "NPC Compiler (npcc)" (di dalam E1)
E11. ApplicationComponent "Contract Project" (di dalam E9)
E12. ApplicationFunction "Parse" (di dalam E10)
E13. DataObject "Main (Dispatcher)" (di dalam E11)
E14. ApplicationFunction "Verify" (di dalam E10)
E15. DataObject "NEO Persistable Classes" (di dalam E11)
E16. ApplicationFunction "CodeGen" (di dalam E10)

Hubungan:
R1. Access dengan accessType=Read dari E10 ke E5 "Reads"
R2. Access dengan accessType=Read dari E10 ke E6 "Reads"
R3. Access dengan accessType=Write dari E16 ke E15 "Creates"
R4. Access dengan accessType=Write dari E16 ke E8 "Creates"
R5. Aggregation dari E3 ke E4 "References"
R6. Flow dari E7 ke E11 "neo-lux"
R7. Aggregation dari E7 ke E4 "References"
R8. Flow dari E7 ke E3 "Entities"
