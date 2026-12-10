Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 23 elemen dan 14 hubungan.
Judul: ModelMateSample1

Elemen:
E1. Container "System.Data namespace"
E2. Container "VetContext1.TestWinForms1 namespace"
E3. Container "Other.ThirdParty namespace"
E4. TechnologyInterface "System.Data.Entity.Utilities.ByteExtensions" (di dalam E1)
E5. ApplicationInterface "VetContext1.TestWinForms1.NewPatientForm" (di dalam E2)
E6. ApplicationInterface "VetContext1.TestWinForms1.MainForm1" (di dalam E2)
E7. ApplicationInterface "VetContext1.TestWinForms1.Program" (di dalam E2)
E8. ApplicationInterface "VetContext1.Helpers" (di dalam E2)
E9. Container "Microsoft .NET Runtime Assemblies"
E10. Container "Application Assemblies"
E11. Container "Other.ThirdParty Assemblies"
E12. SystemSoftware "EntityFramework.dll" (di dalam E9)
E13. ApplicationComponent "VetContext1.TestWinForms1.exe" (di dalam E10)
E14. ApplicationComponent "VetContextHelper.dll" (di dalam E10)
E15. SystemSoftware "mscorlib.dll" (di dalam E9)
E16. Container "Artifacts (Physical Files)"
E17. Artifact "EntityFramework.dll" (di dalam E16)
E18. Artifact "mscorlib.dll" (di dalam E16)
E19. Artifact "VetContext1.TestWinForms1.exe" (di dalam E16)
E20. Artifact "VetContextHelper.dll" (di dalam E16)
E21. Artifact "System.Data.dll" (di dalam E16)
E22. Label "Entities Fully Qualified Namespace = Application Interface Two-Level Namespace = Group Assembly (DLL, EXE, or referenced assembly) = Application Component or System Software"
E23. Label "Relationships Interface-Interface: Method signature (Used By) Interface-Application Component: "Implements Interface" (Used By) Appliction Component-Application Component: "References Assembly" (Used By)"

Hubungan:
R1. Serving dari E4 ke E5 "System.Void Foo1(String)"
R2. Serving dari E4 ke E12 "Implements Interface"
R3. Serving dari E12 ke E13 "References Assembly"
R4. Serving dari E15 ke E12 "References Assembly"
R5. Serving dari E6 ke E13 "Implements Interface"
R6. Serving dari E7 ke E13 "Implements Interface"
R7. Serving dari E5 ke E13 "Implements Interface"
R8. Serving dari E8 ke E14 "Implements Interface"
R9. Serving dari E14 ke E13 "References Assembly"
R10. Realization dari E17 ke E12
R11. Realization dari E18 ke E15
R12. Realization dari E19 ke E13
R13. Realization dari E20 ke E14
R14. Realization dari E21 ke E4
