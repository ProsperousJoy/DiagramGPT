Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 42 elemen dan 35 hubungan.
Judul: ModelMate Graph DB

Elemen:
E1. ApplicationService "ModelMate"
E2. Label "ModelMate Web Services Integration"
E3. ApplicationComponent "ModelMate Desktop Apps"
E4. ApplicationInterface "ModelMate REST API (OData)" (di dalam E1)
E5. ApplicationComponent "ModelMate Web Apps"
E6. ApplicationComponent "ModelMate Mobile Apps"
E7. Label "EFF Integration"
E8. ApplicationComponent "Archi"
E9. ApplicationService "ModelMate EFF Exporter" (di dalam E1)
E10. DataObject "ArchiMate Model Exchange File Format (EFF) File"
E11. ApplicationComponent "EFF compatible modelers (e.g. BiZZdesign, SPARX EA)"
E12. Artifact "ModelViews3.graphml"
E13. Label "ModelMate Graph DB Intregation"
E14. Artifact "ModelViews2.graphml"
E15. Artifact "ModelViews1.graphml"
E16. ApplicationComponent "Linkurious Graph Visulization"
E17. Label "ModelMate API Integration"
E18. ApplicationService "Advanced Heat Map Coloring of Model Views"
E19. ApplicationComponent "Microsoft PowerShell"
E20. ApplicationInterface "ModelMate API" (di dalam E1)
E21. ApplicationComponent "ModelMate ModelView 1 GUI Shell"
E22. TechnologyInterface "RNeo4j"
E23. ApplicationComponent "MS Power BI"
E24. Label "ModelMate Repository Integration"
E25. ApplicationComponent "Splunk"
E26. ApplicationComponent "MS Office (Excel, Access, PowerPivot, ...)"
E27. ApplicationComponent "ModelMate ModelView 1"
E28. TechnologyInterface "Neo4j API"
E29. TechnologyInterface "Neo4j Browser"
E30. Container "CRAN R Archive"
E31. TechnologyFunction "SQL Server Database Engine" (di dalam E1)
E32. ApplicationComponent "R"
E33. ApplicationFunction "Machine Learning"
E34. TechnologyService "Cypher Query Engine"
E35. ApplicationComponent "ModelMate ModelMate Scanner"
E36. ApplicationComponent "ModelMate ModelView 2"
E37. Container "Power BI Visuals Gallery"
E38. DataObject "ModelMate SQL Server Repository" (di dalam E1)
E39. SystemSoftware "Neo4j 3.0.6 Server"
E40. Artifact "ModelMate.graphdb"
E41. ApplicationComponent "Microsoft Power BI"
E42. ApplicationFunction "Power BI Custom Visuals" (di dalam E37)

Hubungan:
R1. Serving dari E4 ke E3 "OData/XML"
R2. Serving dari E4 ke E6 "OData/JSON"
R3. Serving dari E4 ke E5 "OData/XML/JSON"
R4. Serving dari E4 ke E26
R5. Access dengan accessType=Write dari E9 ke E10 "AMEFF"
R6. Access dengan accessType=Write dari E31 ke E38
R7. Serving dari E31 ke E41
R8. Serving dari E31 ke E32
R9. Serving dari E31 ke E26
R10. Serving dari E31 ke E35
R11. Serving dari E20 ke E9
R12. Serving dari E20 ke E19
R13. Access dengan accessType=Write dari E11 ke E10
R14. Access dengan accessType=Write dari E41 ke E38
R15. Access dengan accessType=Write dari E32 ke E38
R16. Realization dari E32 ke E18
R17. Serving dari E33 ke E32
R18. Association dari E18 ke E20
R19. Access dengan accessType=Write dari E8 ke E10
R20. Serving dari E42 ke E41
R21. Access dengan accessType=Write dari E26 ke E38
R22. Access dengan accessType=Write dari E39 ke E40
R23. Serving dari E39 ke E34
R24. Serving dari E34 ke E28
R25. Serving dari E28 ke E29
R26. Serving dari E28 ke E25
R27. Serving dari E28 ke E23
R28. Serving dari E28 ke E16
R29. Serving dari E28 ke E22
R30. Serving dari E28 ke E35
R31. Serving dari E28 ke E21 "Neo4j JSON"
R32. Serving dari E28 ke E36 "GraphML/Neo4j"
R33. Serving dari E22 ke E32
R34. Flow dari E21 ke E27 "GraphML File"
R35. Serving dari E12 ke E21 "GraphML Files"
