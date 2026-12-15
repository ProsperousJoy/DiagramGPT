Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 34 elements and 29 relationships.
Title: ModelMate Cross App

Elements:
E1. Container "ModelMate Web Services"
E2. Label "ModelMate Web Services Integration"
E3. ApplicationComponent "ModelMate Desktop Apps"
E4. ApplicationService "ModelMate Data Service (WCF/WebAPI)" (inside E1)
E5. ApplicationInterface "ModelMate REST API (OData)" (inside E1)
E6. ApplicationComponent "ModelMate Web Apps"
E7. ApplicationComponent "ModelMate Mobile Apps"
E8. Label "AMEFF Integration"
E9. Container "ModelMate API"
E10. ApplicationComponent "Archi"
E11. ApplicationInterface "ModelMate API" (inside E9)
E12. ApplicationInterface "ModelMate EEF Exporter API" (inside E9)
E13. DataObject "ArchiMate Model Exchange File Format (EFF) File"
E14. ApplicationComponent "EFF compatible modelers (e.g. BiZZdesign, SPARX EA)"
E15. ApplicationService "ModelMate Entity Manager" (inside E9)
E16. ApplicationService "ModelMate EFF Exporter" (inside E9)
E17. Label "ModelMate API Integration"
E18. ApplicationService "Advanced Heat Map Coloring of Model Views"
E19. ApplicationComponent "Microsoft PowerShell"
E20. Container "ModelMate DAL"
E21. Container "ModelMate Repository"
E22. ApplicationComponent "ModelMate Library"
E23. DataObject "ModelMate SQL Server Repository" (inside E21)
E24. Label "ModelMate Repository Integration"
E25. ApplicationComponent "MS Office (Excel, Access, PowerPivot, ...)"
E26. Container "CRAN R Archive"
E27. DataObject "ModelMate Entity Model" (inside E20)
E28. TechnologyFunction "SQL Server Database Engine" (inside E21)
E29. ApplicationComponent "R"
E30. ApplicationFunction "Machine Learning"
E31. Container "Power BI Visuals Gallery"
E32. SystemSoftware "SQL Server" (inside E21)
E33. ApplicationComponent "Microsoft Power BI"
E34. ApplicationFunction "Power BI Custom Visuals" (inside E31)

Relationships:
R1. Serving from E15 to E11
R2. Serving from E16 to E12
R3. Access with accessType=Write from E16 to E13 "AMEFF"
R4. Serving from E11 to E19
R5. Serving from E11 to E16
R6. Serving from E11 to E4
R7. Aggregation from E23 to E27
R8. Access with accessType=Write from E28 to E23
R9. Serving from E28 to E22
R10. Serving from E28 to E33
R11. Serving from E28 to E29
R12. Serving from E28 to E25
R13. Serving from E32 to E28
R14. Association from E27 to E22
R15. Serving from E22 to E15
R16. Access with accessType=Write from E14 to E13
R17. Access with accessType=Write from E33 to E23
R18. Access with accessType=Write from E29 to E23
R19. Realization from E29 to E18
R20. Serving from E30 to E29
R21. Association from E18 to E11
R22. Access with accessType=Write from E10 to E13
R23. Serving from E34 to E33
R24. Serving from E5 to E3 "OData/XML"
R25. Serving from E5 to E7 "OData/JSON"
R26. Serving from E5 to E6 "OData/XML/JSON"
R27. Serving from E5 to E25
R28. Serving from E4 to E5
R29. Access with accessType=Write from E25 to E23
