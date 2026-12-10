Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 74 elemen dan 34 hubungan.
Judul: Consolidated architecture

Elemen:
E1. Grouping "SoilWise"
E2. ApplicationComponent "User management"
E3. ApplicationComponent "User Interface: Dashboard"
E4. ApplicationFunction "Sign-up" (di dalam E2)
E5. ApplicationInterface "Map viewer" (di dalam E3)
E6. ApplicationFunction "Atuhentication" (di dalam E2)
E7. ApplicationInterface "Manual data & metadata upload" (di dalam E3)
E8. ApplicationInterface "Data download & export" (di dalam E3)
E9. ApplicationInterface "Metadata & data search & advanced filtering" (di dalam E3)
E10. ApplicationInterface "Chatbot" (di dalam E3)
E11. ApplicationFunction "Authorisation" (di dalam E2)
E12. ApplicationComponent "Data & Knowledge publication"
E13. ApplicationComponent "Data2Knowledge processing"
E14. ApplicationComponent "Collaboration & Networking" (di dalam E1)
E15. ApplicationInterface "Data preview & publication APIs (WMS, WMTS, OGC API Maps, SparQL, OGC WFS, OGC STAC, OGC WCS, OGC API Features)" (di dalam E12)
E16. ApplicationInterface "Sensor measurements APIs (OGC SOS, Sensor Things API)" (di dalam E12)
E17. ApplicationInterface "Metadata publication APIs (CSV, OGC API Records)" (di dalam E12)
E18. ApplicationInterface "Knowledge extraction API" (di dalam E12)
E19. ApplicationFunction "Generating soil health maps" (di dalam E13)
E20. ApplicationComponent "Enhancing metadata items" (di dalam E13)
E21. ApplicationFunction "Extraction of KPIs from data" (di dalam E13)
E22. ApplicationComponent "Feedback on data quality" (di dalam E14)
E23. ApplicationInterface "SPARQL end-point" (di dalam E12)
E24. ApplicationComponent "Sophisticated LLM" (di dalam E13)
E25. ApplicationComponent "Alignment with existing data" (di dalam E13)
E26. ApplicationComponent "Soil Events" (di dalam E14)
E27. ApplicationComponent "High-value data & knowledge identification" (di dalam E13)
E28. ApplicationComponent "AI, ML" (di dalam E13)
E29. ApplicationComponent "Map Server" (di dalam E12)
E30. ApplicationComponent "Sensor Server (Broker)" (di dalam E12)
E31. ApplicationComponent "Catalogue Server" (di dalam E12)
E32. ApplicationComponent "Knowledge graph" (di dalam E12)
E33. ApplicationComponent "Certification & governance management"
E34. ApplicationComponent "SoilWise Data Spaces" (di dalam E33)
E35. ApplicationComponent "Data processing"
E36. ApplicationComponent "Persistent Identifier Mint" (di dalam E35)
E37. ApplicationComponent "Interoperability (ETL)" (di dalam E35)
E38. ApplicationComponent "Data quality assurance" (di dalam E35)
E39. ApplicationComponent "Coordinates transformation" (di dalam E35)
E40. ApplicationComponent "Ingestion"
E41. ApplicationComponent "Repository Cloud storage"
E42. ApplicationComponent "Data duplicities discovery" (di dalam E36)
E43. ApplicationComponent "INSPIRE interoperability aligner" (di dalam E37)
E44. ApplicationComponent "Metadata completeness" (di dalam E38)
E45. ApplicationComponent "Units of measurements transformation" (di dalam E35)
E46. ApplicationComponent "Automatic knowledge ingestion" (di dalam E40)
E47. ApplicationComponent "Knowledge sources log" (di dalam E41)
E48. DataObject "Data model" (di dalam E41)
E49. ApplicationComponent "Database for uploaded data" (di dalam E41)
E50. ApplicationComponent "Link persistence validator" (di dalam E36)
E51. ApplicationComponent "Metadata validation (ETS/ATS)" (di dalam E35)
E52. ApplicationComponent "Automatic metadata interlinking" (di dalam E35)
E53. ApplicationComponent "Automatic metadata harvesting" (di dalam E40)
E54. ApplicationComponent "Metadata store" (di dalam E41)
E55. DataObject "Metadata scheme" (di dalam E41)
E56. ApplicationComponent "Database for processed and high-value data" (di dalam E41)
E57. ApplicationComponent "Usage Monitoring & Statistics"
E58. ApplicationComponent "Health monitoring"
E59. ApplicationComponent "GIT versioning system"
E60. ApplicationComponent "Containerization"
E61. Grouping "Data & Knowledge providers"
E62. ApplicationComponent "Zenodo" (di dalam E61)
E63. ApplicationComponent "INSPIRE Geoportal" (di dalam E61)
E64. ApplicationComponent "LUCAS" (di dalam E61)
E65. ApplicationComponent "CORDIS" (di dalam E61)
E66. ApplicationComponent "INNOVAR" (di dalam E61)
E67. ApplicationComponent "Dataverse" (di dalam E61)
E68. ApplicationComponent "National Geoportals" (di dalam E61)
E69. ApplicationComponent "ESDAC" (di dalam E61)
E70. ApplicationComponent "Copernicus Open Access Hub" (di dalam E61)
E71. ApplicationComponent "ORCaSa" (di dalam E61)
E72. ApplicationComponent "BonaRes" (di dalam E61)
E73. ApplicationComponent "Regional Geoportals" (di dalam E61)
E74. ApplicationComponent "EUSO" (di dalam E61)

Hubungan:
R1. Triggering dari E40 ke E33
R2. Serving dari E40 ke E7
R3. Flow dari E46 ke E47
R4. Flow dari E53 ke E54
R5. Flow dari E41 ke E12
R6. Flow dari E41 ke E35
R7. Flow dari E35 ke E13
R8. Flow dari E35 ke E41
R9. Flow dari E36 ke E32
R10. Flow dari E13 ke E12
R11. Flow dari E13 ke E35
R12. Flow dari E24 ke E10
R13. Triggering dari E2 ke E12
R14. Triggering dari E2 ke E3
R15. Triggering dari E2 ke E14
R16. Triggering dari E2 ke E33
R17. Flow dari E12 ke E14
R18. Flow dari E12 ke E3
R19. Serving dari E29 ke E15
R20. Serving dari E29 ke E8
R21. Serving dari E30 ke E16
R22. Serving dari E31 ke E17
R23. Triggering dari E31 ke E9
R24. Serving dari E15 ke E5
R25. Triggering dari E32 ke E27
R26. Triggering dari E32 ke E24
R27. Serving dari E32 ke E23
R28. Serving dari E23 ke E18
R29. Serving dari E23 ke E10
R30. Flow dari E61 ke E40
R31. Association dari E60 ke E1
R32. Association dari E59 ke E1
R33. Association dari E58 ke E1
R34. Association dari E57 ke E1
