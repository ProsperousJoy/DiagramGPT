Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 43 elemen dan 28 hubungan.
Judul: Application and Technology view - future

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
E12. ApplicationComponent "De-Identification"
E13. ApplicationComponent "Data Store"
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
E35. Node "Kibana" (di dalam E19)
E36. Artifact "QuestionnaireResponse" (di dalam E29)
E37. Node "POS (API-enabled)"
E38. Node "API Service"
E39. Artifact "QRs"
E40. TechnologyInterface "Data Extraction Service"
E41. Artifact "Legacy data"
E42. Node "Bulk Import"
E43. Artifact "QRs"

Hubungan:
R1. Access dengan accessType=Write dari E22 ke E23
R2. Realization dari E29 ke E13
R3. Realization dari E19 ke E9
R4. Association dari E30 ke E29
R5. Triggering dari E37 ke E38
R6. Access dengan accessType=Write dari E38 ke E39
R7. Realization dari E38 ke E10
R8. Access dengan accessType=Write dari E40 ke E39
R9. Access dengan accessType=Write dari E40 ke E23
R10. Access dengan accessType=Write dari E40 ke E31
R11. Access dengan accessType=Write dari E40 ke E43
R12. Flow dari E11 ke E13
R13. Flow dari E10 ke E11
R14. Realization dari E21 ke E10
R15. Triggering dari E21 ke E20
R16. Triggering dari E21 ke E22
R17. Realization dari E14 ke E3
R18. Access dengan accessType=Write dari E14 ke E31
R19. Association dari E16 ke E29
R20. Realization dari E16 ke E1
R21. Association dari E3 ke E13
R22. Association dari E13 ke E1
R23. Association dari E13 ke E2
R24. Flow dari E13 ke E12
R25. Association dari E17 ke E29
R26. Flow dari E12 ke E9
R27. Access dengan accessType=Write dari E42 ke E41
R28. Access dengan accessType=Write dari E42 ke E43
