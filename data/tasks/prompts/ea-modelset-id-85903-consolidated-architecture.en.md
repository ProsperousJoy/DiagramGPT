Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 74 elements and 34 relationships.
Title: Consolidated architecture

Elements:
E1. Grouping "SoilWise"
E2. ApplicationComponent "User management"
E3. ApplicationComponent "User Interface: Dashboard"
E4. ApplicationFunction "Sign-up" (inside E2)
E5. ApplicationInterface "Map viewer" (inside E3)
E6. ApplicationFunction "Atuhentication" (inside E2)
E7. ApplicationInterface "Manual data & metadata upload" (inside E3)
E8. ApplicationInterface "Data download & export" (inside E3)
E9. ApplicationInterface "Metadata & data search & advanced filtering" (inside E3)
E10. ApplicationInterface "Chatbot" (inside E3)
E11. ApplicationFunction "Authorisation" (inside E2)
E12. ApplicationComponent "Data & Knowledge publication"
E13. ApplicationComponent "Data2Knowledge processing"
E14. ApplicationComponent "Collaboration & Networking" (inside E1)
E15. ApplicationInterface "Data preview & publication APIs (WMS, WMTS, OGC API Maps, SparQL, OGC WFS, OGC STAC, OGC WCS, OGC API Features)" (inside E12)
E16. ApplicationInterface "Sensor measurements APIs (OGC SOS, Sensor Things API)" (inside E12)
E17. ApplicationInterface "Metadata publication APIs (CSV, OGC API Records)" (inside E12)
E18. ApplicationInterface "Knowledge extraction API" (inside E12)
E19. ApplicationFunction "Generating soil health maps" (inside E13)
E20. ApplicationComponent "Enhancing metadata items" (inside E13)
E21. ApplicationFunction "Extraction of KPIs from data" (inside E13)
E22. ApplicationComponent "Feedback on data quality" (inside E14)
E23. ApplicationInterface "SPARQL end-point" (inside E12)
E24. ApplicationComponent "Sophisticated LLM" (inside E13)
E25. ApplicationComponent "Alignment with existing data" (inside E13)
E26. ApplicationComponent "Soil Events" (inside E14)
E27. ApplicationComponent "High-value data & knowledge identification" (inside E13)
E28. ApplicationComponent "AI, ML" (inside E13)
E29. ApplicationComponent "Map Server" (inside E12)
E30. ApplicationComponent "Sensor Server (Broker)" (inside E12)
E31. ApplicationComponent "Catalogue Server" (inside E12)
E32. ApplicationComponent "Knowledge graph" (inside E12)
E33. ApplicationComponent "Certification & governance management"
E34. ApplicationComponent "SoilWise Data Spaces" (inside E33)
E35. ApplicationComponent "Data processing"
E36. ApplicationComponent "Persistent Identifier Mint" (inside E35)
E37. ApplicationComponent "Interoperability (ETL)" (inside E35)
E38. ApplicationComponent "Data quality assurance" (inside E35)
E39. ApplicationComponent "Coordinates transformation" (inside E35)
E40. ApplicationComponent "Ingestion"
E41. ApplicationComponent "Repository Cloud storage"
E42. ApplicationComponent "Data duplicities discovery" (inside E36)
E43. ApplicationComponent "INSPIRE interoperability aligner" (inside E37)
E44. ApplicationComponent "Metadata completeness" (inside E38)
E45. ApplicationComponent "Units of measurements transformation" (inside E35)
E46. ApplicationComponent "Automatic knowledge ingestion" (inside E40)
E47. ApplicationComponent "Knowledge sources log" (inside E41)
E48. DataObject "Data model" (inside E41)
E49. ApplicationComponent "Database for uploaded data" (inside E41)
E50. ApplicationComponent "Link persistence validator" (inside E36)
E51. ApplicationComponent "Metadata validation (ETS/ATS)" (inside E35)
E52. ApplicationComponent "Automatic metadata interlinking" (inside E35)
E53. ApplicationComponent "Automatic metadata harvesting" (inside E40)
E54. ApplicationComponent "Metadata store" (inside E41)
E55. DataObject "Metadata scheme" (inside E41)
E56. ApplicationComponent "Database for processed and high-value data" (inside E41)
E57. ApplicationComponent "Usage Monitoring & Statistics"
E58. ApplicationComponent "Health monitoring"
E59. ApplicationComponent "GIT versioning system"
E60. ApplicationComponent "Containerization"
E61. Grouping "Data & Knowledge providers"
E62. ApplicationComponent "Zenodo" (inside E61)
E63. ApplicationComponent "INSPIRE Geoportal" (inside E61)
E64. ApplicationComponent "LUCAS" (inside E61)
E65. ApplicationComponent "CORDIS" (inside E61)
E66. ApplicationComponent "INNOVAR" (inside E61)
E67. ApplicationComponent "Dataverse" (inside E61)
E68. ApplicationComponent "National Geoportals" (inside E61)
E69. ApplicationComponent "ESDAC" (inside E61)
E70. ApplicationComponent "Copernicus Open Access Hub" (inside E61)
E71. ApplicationComponent "ORCaSa" (inside E61)
E72. ApplicationComponent "BonaRes" (inside E61)
E73. ApplicationComponent "Regional Geoportals" (inside E61)
E74. ApplicationComponent "EUSO" (inside E61)

Relationships:
R1. Triggering from E40 to E33
R2. Serving from E40 to E7
R3. Flow from E46 to E47
R4. Flow from E53 to E54
R5. Flow from E41 to E12
R6. Flow from E41 to E35
R7. Flow from E35 to E13
R8. Flow from E35 to E41
R9. Flow from E36 to E32
R10. Flow from E13 to E12
R11. Flow from E13 to E35
R12. Flow from E24 to E10
R13. Triggering from E2 to E12
R14. Triggering from E2 to E3
R15. Triggering from E2 to E14
R16. Triggering from E2 to E33
R17. Flow from E12 to E14
R18. Flow from E12 to E3
R19. Serving from E29 to E15
R20. Serving from E29 to E8
R21. Serving from E30 to E16
R22. Serving from E31 to E17
R23. Triggering from E31 to E9
R24. Serving from E15 to E5
R25. Triggering from E32 to E27
R26. Triggering from E32 to E24
R27. Serving from E32 to E23
R28. Serving from E23 to E18
R29. Serving from E23 to E10
R30. Flow from E61 to E40
R31. Association from E60 to E1
R32. Association from E59 to E1
R33. Association from E58 to E1
R34. Association from E57 to E1
