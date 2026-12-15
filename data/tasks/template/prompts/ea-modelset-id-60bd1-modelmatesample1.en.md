Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 23 elements and 14 relationships.
Title: ModelMateSample1

Elements:
E1. Container "System.Data namespace"
E2. Container "VetContext1.TestWinForms1 namespace"
E3. Container "Other.ThirdParty namespace"
E4. TechnologyInterface "System.Data.Entity.Utilities.ByteExtensions" (inside E1)
E5. ApplicationInterface "VetContext1.TestWinForms1.NewPatientForm" (inside E2)
E6. ApplicationInterface "VetContext1.TestWinForms1.MainForm1" (inside E2)
E7. ApplicationInterface "VetContext1.TestWinForms1.Program" (inside E2)
E8. ApplicationInterface "VetContext1.Helpers" (inside E2)
E9. Container "Microsoft .NET Runtime Assemblies"
E10. Container "Application Assemblies"
E11. Container "Other.ThirdParty Assemblies"
E12. SystemSoftware "EntityFramework.dll" (inside E9)
E13. ApplicationComponent "VetContext1.TestWinForms1.exe" (inside E10)
E14. ApplicationComponent "VetContextHelper.dll" (inside E10)
E15. SystemSoftware "mscorlib.dll" (inside E9)
E16. Container "Artifacts (Physical Files)"
E17. Artifact "EntityFramework.dll" (inside E16)
E18. Artifact "mscorlib.dll" (inside E16)
E19. Artifact "VetContext1.TestWinForms1.exe" (inside E16)
E20. Artifact "VetContextHelper.dll" (inside E16)
E21. Artifact "System.Data.dll" (inside E16)
E22. Label "Entities Fully Qualified Namespace = Application Interface Two-Level Namespace = Group Assembly (DLL, EXE, or referenced assembly) = Application Component or System Software"
E23. Label "Relationships Interface-Interface: Method signature (Used By) Interface-Application Component: "Implements Interface" (Used By) Appliction Component-Application Component: "References Assembly" (Used By)"

Relationships:
R1. Serving from E4 to E5 "System.Void Foo1(String)"
R2. Serving from E4 to E12 "Implements Interface"
R3. Serving from E12 to E13 "References Assembly"
R4. Serving from E15 to E12 "References Assembly"
R5. Serving from E6 to E13 "Implements Interface"
R6. Serving from E7 to E13 "Implements Interface"
R7. Serving from E5 to E13 "Implements Interface"
R8. Serving from E8 to E14 "Implements Interface"
R9. Serving from E14 to E13 "References Assembly"
R10. Realization from E17 to E12
R11. Realization from E18 to E15
R12. Realization from E19 to E13
R13. Realization from E20 to E14
R14. Realization from E21 to E4
