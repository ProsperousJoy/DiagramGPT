Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 29 elements and 8 relationships.
Title: Applicatieontwikkeling en -onderhoud mapping

Elements:
E1. Container "Thema-architectuur applicatieontwikkeling en -onderhoud"
E2. Grouping "Niet domeingebonden" (inside E1)
E3. Grouping "Applicatieontwikkeling en -onderhoud" (inside E2)
E4. ApplicationService "Ontwikkelen van applicaties" (inside E3)
E5. ApplicationService "Testen van applicaties" (inside E3)
E6. ApplicationService "Coördineren van releases" (inside E3)
E7. ApplicationComponent "Software-testcomponent" (inside E5)
E8. ApplicationComponent "Software-releasecomponent" (inside E6)
E9. ApplicationComponent "Software-ontwikkelcomponent" (inside E4)
E10. TechnologyService "Ontwikkel- en testservices" (inside E1)
E11. TechnologyService "Ontwikkelservices" (inside E10)
E12. TechnologyService "Release- en buildcoördinatie" (inside E10)
E13. SystemSoftware "Code editor" (inside E11)
E14. SystemSoftware "CI/CD-tool" (inside E12)
E15. SystemSoftware "Code scanner" (inside E11)
E16. TechnologyService "Testservices" (inside E10)
E17. SystemSoftware "Versiebeheertool" (inside E11)
E18. SystemSoftware "Testtool" (inside E16)
E19. SystemSoftware "Buildtool" (inside E11)
E20. SystemSoftware "Containerisatietool" (inside E11)
E21. TechnologyService "Beheerservices" (inside E1)
E22. TechnologyService "Release-uitvoering" (inside E21)
E23. SystemSoftware "Deploymentcomponent" (inside E22)
E24. TechnologyService "Beveiligingsservices" (inside E1)
E25. TechnologyService "Kwetsbaarheid detectie" (inside E24)
E26. TechnologyService "Versleuteling" (inside E24)
E27. SystemSoftware "Vulnerability scan-component" (inside E25)
E28. SystemSoftware "Sleutelbeheercomponent" (inside E26)
E29. SystemSoftware "Pentest component" (inside E25)

Relationships:
R1. Serving from E12 to E9
R2. Serving from E12 to E8
R3. Serving from E12 to E7
R4. Serving from E11 to E9
R5. Serving from E16 to E7
R6. Serving from E22 to E8
R7. Serving from E26 to E8
R8. Serving from E25 to E7
