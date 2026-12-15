Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 29 elemen dan 8 hubungan.
Judul: Applicatieontwikkeling en -onderhoud mapping

Elemen:
E1. Container "Thema-architectuur applicatieontwikkeling en -onderhoud"
E2. Grouping "Niet domeingebonden" (di dalam E1)
E3. Grouping "Applicatieontwikkeling en -onderhoud" (di dalam E2)
E4. ApplicationService "Ontwikkelen van applicaties" (di dalam E3)
E5. ApplicationService "Testen van applicaties" (di dalam E3)
E6. ApplicationService "Coördineren van releases" (di dalam E3)
E7. ApplicationComponent "Software-testcomponent" (di dalam E5)
E8. ApplicationComponent "Software-releasecomponent" (di dalam E6)
E9. ApplicationComponent "Software-ontwikkelcomponent" (di dalam E4)
E10. TechnologyService "Ontwikkel- en testservices" (di dalam E1)
E11. TechnologyService "Ontwikkelservices" (di dalam E10)
E12. TechnologyService "Release- en buildcoördinatie" (di dalam E10)
E13. SystemSoftware "Code editor" (di dalam E11)
E14. SystemSoftware "CI/CD-tool" (di dalam E12)
E15. SystemSoftware "Code scanner" (di dalam E11)
E16. TechnologyService "Testservices" (di dalam E10)
E17. SystemSoftware "Versiebeheertool" (di dalam E11)
E18. SystemSoftware "Testtool" (di dalam E16)
E19. SystemSoftware "Buildtool" (di dalam E11)
E20. SystemSoftware "Containerisatietool" (di dalam E11)
E21. TechnologyService "Beheerservices" (di dalam E1)
E22. TechnologyService "Release-uitvoering" (di dalam E21)
E23. SystemSoftware "Deploymentcomponent" (di dalam E22)
E24. TechnologyService "Beveiligingsservices" (di dalam E1)
E25. TechnologyService "Kwetsbaarheid detectie" (di dalam E24)
E26. TechnologyService "Versleuteling" (di dalam E24)
E27. SystemSoftware "Vulnerability scan-component" (di dalam E25)
E28. SystemSoftware "Sleutelbeheercomponent" (di dalam E26)
E29. SystemSoftware "Pentest component" (di dalam E25)

Hubungan:
R1. Serving dari E12 ke E9
R2. Serving dari E12 ke E8
R3. Serving dari E12 ke E7
R4. Serving dari E11 ke E9
R5. Serving dari E16 ke E7
R6. Serving dari E22 ke E8
R7. Serving dari E26 ke E8
R8. Serving dari E25 ke E7
