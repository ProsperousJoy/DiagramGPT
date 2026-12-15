Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 16 elements and 8 relationships.
Title: NEO Persistable Classes Platform 2.1

Elements:
E1. Container "NPC Workbench (Visual Studio)"
E2. Container "Off-Chain App"
E3. ApplicationComponent "Client Project [ASP.NET, WinForms, WPF, Xamarin (Android, iOS), Console App]"
E4. ApplicationComponent "Model Project" (inside E1)
E5. DataObject "Reusable Entity Models" (inside E4)
E6. DataObject "Resuable Entity Custom Methods" (inside E4)
E7. ApplicationComponent "Driver Project"
E8. DataObject "Contract Driver Classes" (inside E7)
E9. Container "On-Chain Smart Contract"
E10. ApplicationComponent "NPC Compiler (npcc)" (inside E1)
E11. ApplicationComponent "Contract Project" (inside E9)
E12. ApplicationFunction "Parse" (inside E10)
E13. DataObject "Main (Dispatcher)" (inside E11)
E14. ApplicationFunction "Verify" (inside E10)
E15. DataObject "NEO Persistable Classes" (inside E11)
E16. ApplicationFunction "CodeGen" (inside E10)

Relationships:
R1. Access with accessType=Read from E10 to E5 "Reads"
R2. Access with accessType=Read from E10 to E6 "Reads"
R3. Access with accessType=Write from E16 to E15 "Creates"
R4. Access with accessType=Write from E16 to E8 "Creates"
R5. Aggregation from E3 to E4 "References"
R6. Flow from E7 to E11 "neo-lux"
R7. Aggregation from E7 to E4 "References"
R8. Flow from E7 to E3 "Entities"
