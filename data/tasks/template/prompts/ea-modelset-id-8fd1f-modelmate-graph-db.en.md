Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 42 elements and 35 relationships.
Title: ModelMate Graph DB

Elements:
E1. ApplicationService "ModelMate"
E2. Label "ModelMate Web Services Integration"
E3. ApplicationComponent "ModelMate Desktop Apps"
E4. ApplicationInterface "ModelMate REST API (OData)" (inside E1)
E5. ApplicationComponent "ModelMate Web Apps"
E6. ApplicationComponent "ModelMate Mobile Apps"
E7. Label "EFF Integration"
E8. ApplicationComponent "Archi"
E9. ApplicationService "ModelMate EFF Exporter" (inside E1)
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
E20. ApplicationInterface "ModelMate API" (inside E1)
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
E31. TechnologyFunction "SQL Server Database Engine" (inside E1)
E32. ApplicationComponent "R"
E33. ApplicationFunction "Machine Learning"
E34. TechnologyService "Cypher Query Engine"
E35. ApplicationComponent "ModelMate ModelMate Scanner"
E36. ApplicationComponent "ModelMate ModelView 2"
E37. Container "Power BI Visuals Gallery"
E38. DataObject "ModelMate SQL Server Repository" (inside E1)
E39. SystemSoftware "Neo4j 3.0.6 Server"
E40. Artifact "ModelMate.graphdb"
E41. ApplicationComponent "Microsoft Power BI"
E42. ApplicationFunction "Power BI Custom Visuals" (inside E37)

Relationships:
R1. Serving from E4 to E3 "OData/XML"
R2. Serving from E4 to E6 "OData/JSON"
R3. Serving from E4 to E5 "OData/XML/JSON"
R4. Serving from E4 to E26
R5. Access with accessType=Write from E9 to E10 "AMEFF"
R6. Access with accessType=Write from E31 to E38
R7. Serving from E31 to E41
R8. Serving from E31 to E32
R9. Serving from E31 to E26
R10. Serving from E31 to E35
R11. Serving from E20 to E9
R12. Serving from E20 to E19
R13. Access with accessType=Write from E11 to E10
R14. Access with accessType=Write from E41 to E38
R15. Access with accessType=Write from E32 to E38
R16. Realization from E32 to E18
R17. Serving from E33 to E32
R18. Association from E18 to E20
R19. Access with accessType=Write from E8 to E10
R20. Serving from E42 to E41
R21. Access with accessType=Write from E26 to E38
R22. Access with accessType=Write from E39 to E40
R23. Serving from E39 to E34
R24. Serving from E34 to E28
R25. Serving from E28 to E29
R26. Serving from E28 to E25
R27. Serving from E28 to E23
R28. Serving from E28 to E16
R29. Serving from E28 to E22
R30. Serving from E28 to E35
R31. Serving from E28 to E21 "Neo4j JSON"
R32. Serving from E28 to E36 "GraphML/Neo4j"
R33. Serving from E22 to E32
R34. Flow from E21 to E27 "GraphML File"
R35. Serving from E12 to E21 "GraphML Files"
