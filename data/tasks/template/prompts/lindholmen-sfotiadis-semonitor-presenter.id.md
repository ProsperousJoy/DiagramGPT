Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 13 elemen dan 3 hubungan.
Judul: Presenter

Elemen:
E1. Class "ReleaseHistory"
E2. Class "Presenter"
E3. Operation "createNewHistory" (di dalam E2)
E4. Operation "createReport" (di dalam E2)
E5. Operation "showLawView" (di dalam E2)
E6. Operation "showMainView" (di dalam E2)
E7. Operation "saveReport" (di dalam E2)
E8. Operation "saveLawEvaluation" (di dalam E2)
E9. Operation "selectRH" (di dalam E2)
E10. Class "RHParser"
E11. Class "ReportGenerator"
E12. Class "MainView"
E13. Class "LawView"

Hubungan:
R1. Dependency dari E2 ke E11
R2. Dependency dari E2 ke E10
R3. Association dengan aggregation=composite dari E1 ke E2
