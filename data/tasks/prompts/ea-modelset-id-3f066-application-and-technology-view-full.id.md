Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 43 elemen dan 31 hubungan.
Judul: Application and Technology view - Full

Elemen:
E1. ApplicationComponent "ID Matching and Reconciliation"
E2. ApplicationComponent "Case Screening and Indexing"
E3. ApplicationComponent "De-identification"
E4. ApplicationFunction "Match" (di dalam E1)
E5. ApplicationFunction "Merge" (di dalam E1)
E6. ApplicationFunction "Case Finding" (di dalam E2)
E7. ApplicationFunction "Screening" (di dalam E2)
E8. ApplicationFunction "Confirmation" (di dalam E2)
E9. ApplicationComponent "Reporting and Visualization"
E10. ApplicationComponent "Data Collection"
E11. ApplicationComponent "Data Extraction"
E12. ApplicationComponent "Data Store"
E13. ApplicationComponent "De-Identification"
E14. Node "De-identification service"
E15. Node "OpenHIM"
E16. Node "Web UI"
E17. Node "Case Indexing and Matching"
E18. Node "HAPI"
E19. Node "ELK"
E20. Node "POS"
E21. Node "Pull Adapter"
E22. Node "Mediator" (di dalam E15)
E23. Artifact "QRs" (di dalam E15)
E24. TechnologyFunction "Match" (di dalam E16)
E25. TechnologyFunction "Merge" (di dalam E16)
E26. TechnologyFunction "Case Finding" (di dalam E17)
E27. TechnologyFunction "Case Screening" (di dalam E17)
E28. TechnologyFunction "Case Confirm" (di dalam E17)
E29. Node "HAPI FHIR Repository" (di dalam E18)
E30. Node "Data repository" (di dalam E19)
E31. Artifact "Extracted resources" (di dalam E29)
E32. Artifact "Patient" (di dalam E31)
E33. Artifact "Condition" (di dalam E31)
E34. Artifact "Observation" (di dalam E31)
E35. TechnologyInterface "Data Extraction Service"
E36. Node "SQL DB"
E37. Node "Kibana" (di dalam E19)
E38. Artifact "QuestionnaireResponse" (di dalam E29)
E39. Node "API Service"
E40. Node "POS (API-enabled)"
E41. TechnologyInterface "Data Extraction Service 2"
E42. Artifact "QRs"
E43. TechnologyFunction "De-identification"

Hubungan:
R1. Access dengan accessType=Write dari E22 ke E23
R2. Realization dari E29 ke E12
R3. Realization dari E19 ke E9
R4. Association dari E30 ke E29
R5. Triggering dari E40 ke E39
R6. Realization dari E39 ke E10
R7. Access dengan accessType=Write dari E39 ke E42
R8. Access dengan accessType=Write dari E35 ke E31
R9. Access dengan accessType=Write dari E35 ke E23
R10. Access dengan accessType=Write dari E35 ke E42
R11. Flow dari E11 ke E12
R12. Flow dari E10 ke E11
R13. Triggering dari E21 ke E20
R14. Triggering dari E21 ke E22
R15. Realization dari E21 ke E10
R16. Access dengan accessType=Write dari E14 ke E31
R17. Realization dari E14 ke E3
R18. Flow dari E36 ke E30
R19. Realization dari E36 ke E12
R20. Association dari E16 ke E36
R21. Realization dari E16 ke E1
R22. Association dari E16 ke E29
R23. Access dengan accessType=Write dari E41 ke E38
R24. Flow dari E41 ke E36
R25. Association dari E3 ke E12
R26. Association dari E12 ke E1
R27. Association dari E12 ke E2
R28. Flow dari E12 ke E13
R29. Association dari E17 ke E36
R30. Association dari E17 ke E29
R31. Flow dari E13 ke E9
