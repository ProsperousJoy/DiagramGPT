Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 34 elemen dan 29 hubungan.
Judul: ModelMate Cross App

Elemen:
E1. Container "ModelMate Web Services"
E2. Label "ModelMate Web Services Integration"
E3. ApplicationComponent "ModelMate Desktop Apps"
E4. ApplicationService "ModelMate Data Service (WCF/WebAPI)" (di dalam E1)
E5. ApplicationInterface "ModelMate REST API (OData)" (di dalam E1)
E6. ApplicationComponent "ModelMate Web Apps"
E7. ApplicationComponent "ModelMate Mobile Apps"
E8. Label "AMEFF Integration"
E9. Container "ModelMate API"
E10. ApplicationComponent "Archi"
E11. ApplicationInterface "ModelMate API" (di dalam E9)
E12. ApplicationInterface "ModelMate EEF Exporter API" (di dalam E9)
E13. DataObject "ArchiMate Model Exchange File Format (EFF) File"
E14. ApplicationComponent "EFF compatible modelers (e.g. BiZZdesign, SPARX EA)"
E15. ApplicationService "ModelMate Entity Manager" (di dalam E9)
E16. ApplicationService "ModelMate EFF Exporter" (di dalam E9)
E17. Label "ModelMate API Integration"
E18. ApplicationService "Advanced Heat Map Coloring of Model Views"
E19. ApplicationComponent "Microsoft PowerShell"
E20. Container "ModelMate DAL"
E21. Container "ModelMate Repository"
E22. ApplicationComponent "ModelMate Library"
E23. DataObject "ModelMate SQL Server Repository" (di dalam E21)
E24. Label "ModelMate Repository Integration"
E25. ApplicationComponent "MS Office (Excel, Access, PowerPivot, ...)"
E26. Container "CRAN R Archive"
E27. DataObject "ModelMate Entity Model" (di dalam E20)
E28. TechnologyFunction "SQL Server Database Engine" (di dalam E21)
E29. ApplicationComponent "R"
E30. ApplicationFunction "Machine Learning"
E31. Container "Power BI Visuals Gallery"
E32. SystemSoftware "SQL Server" (di dalam E21)
E33. ApplicationComponent "Microsoft Power BI"
E34. ApplicationFunction "Power BI Custom Visuals" (di dalam E31)

Hubungan:
R1. Serving dari E15 ke E11
R2. Serving dari E16 ke E12
R3. Access dengan accessType=Write dari E16 ke E13 "AMEFF"
R4. Serving dari E11 ke E19
R5. Serving dari E11 ke E16
R6. Serving dari E11 ke E4
R7. Aggregation dari E23 ke E27
R8. Access dengan accessType=Write dari E28 ke E23
R9. Serving dari E28 ke E22
R10. Serving dari E28 ke E33
R11. Serving dari E28 ke E29
R12. Serving dari E28 ke E25
R13. Serving dari E32 ke E28
R14. Association dari E27 ke E22
R15. Serving dari E22 ke E15
R16. Access dengan accessType=Write dari E14 ke E13
R17. Access dengan accessType=Write dari E33 ke E23
R18. Access dengan accessType=Write dari E29 ke E23
R19. Realization dari E29 ke E18
R20. Serving dari E30 ke E29
R21. Association dari E18 ke E11
R22. Access dengan accessType=Write dari E10 ke E13
R23. Serving dari E34 ke E33
R24. Serving dari E5 ke E3 "OData/XML"
R25. Serving dari E5 ke E7 "OData/JSON"
R26. Serving dari E5 ke E6 "OData/XML/JSON"
R27. Serving dari E5 ke E25
R28. Serving dari E4 ke E5
R29. Access dengan accessType=Write dari E25 ke E23
