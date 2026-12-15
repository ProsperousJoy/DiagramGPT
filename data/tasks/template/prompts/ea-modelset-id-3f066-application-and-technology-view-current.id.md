Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 41 elemen dan 26 hubungan.
Judul: Application and Technology view - current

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
E13. Node "De-identification service"
E14. Node "OpenHIM"
E15. Node "Web UI"
E16. Node "Case Indexing and Matching"
E17. Node "HAPI"
E18. Node "ELK"
E19. Node "POS"
E20. Node "Pull Adapter"
E21. Node "Mediator" (di dalam E14)
E22. Artifact "QRs" (di dalam E14)
E23. TechnologyFunction "Match" (di dalam E15)
E24. TechnologyFunction "Merge" (di dalam E15)
E25. TechnologyFunction "Case Finding" (di dalam E16)
E26. TechnologyFunction "Case Screening" (di dalam E16)
E27. TechnologyFunction "Case Confirm" (di dalam E16)
E28. Node "HAPI FHIR Repository" (di dalam E17)
E29. Node "Data repository" (di dalam E18)
E30. Artifact "Extracted resources" (di dalam E28)
E31. Artifact "Patient" (di dalam E30)
E32. Artifact "Condition" (di dalam E30)
E33. Artifact "Observation" (di dalam E30)
E34. TechnologyInterface "Data Extraction Service"
E35. Node "SQL DB"
E36. Node "Kibana" (di dalam E18)
E37. Artifact "QuestionnaireResponse" (di dalam E28)
E38. Node "API Service"
E39. Node "POS (API-enabled)"
E40. TechnologyInterface "Data Extraction Service 2"
E41. Artifact "QRs"

Hubungan:
R1. Access dengan accessType=Write dari E21 ke E22
R2. Realization dari E28 ke E12
R3. Realization dari E18 ke E9
R4. Triggering dari E39 ke E38
R5. Access dengan accessType=Write dari E38 ke E41
R6. Realization dari E38 ke E10
R7. Access dengan accessType=Write dari E34 ke E22
R8. Access dengan accessType=Write dari E34 ke E41
R9. Access dengan accessType=Write dari E34 ke E30
R10. Flow dari E11 ke E12
R11. Flow dari E10 ke E11
R12. Triggering dari E20 ke E19
R13. Triggering dari E20 ke E21
R14. Realization dari E20 ke E10
R15. Access dengan accessType=Write dari E13 ke E30
R16. Realization dari E13 ke E3
R17. Flow dari E35 ke E29
R18. Realization dari E35 ke E12
R19. Realization dari E15 ke E1
R20. Association dari E15 ke E35
R21. Flow dari E40 ke E35
R22. Access dengan accessType=Write dari E40 ke E37
R23. Association dari E3 ke E12
R24. Association dari E12 ke E1
R25. Association dari E12 ke E2
R26. Association dari E16 ke E35
