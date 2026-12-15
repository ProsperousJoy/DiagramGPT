Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 43 elements and 31 relationships.
Title: Application and Technology view - Full

Elements:
E1. ApplicationComponent "ID Matching and Reconciliation"
E2. ApplicationComponent "Case Screening and Indexing"
E3. ApplicationComponent "De-identification"
E4. ApplicationFunction "Match" (inside E1)
E5. ApplicationFunction "Merge" (inside E1)
E6. ApplicationFunction "Case Finding" (inside E2)
E7. ApplicationFunction "Screening" (inside E2)
E8. ApplicationFunction "Confirmation" (inside E2)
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
E22. Node "Mediator" (inside E15)
E23. Artifact "QRs" (inside E15)
E24. TechnologyFunction "Match" (inside E16)
E25. TechnologyFunction "Merge" (inside E16)
E26. TechnologyFunction "Case Finding" (inside E17)
E27. TechnologyFunction "Case Screening" (inside E17)
E28. TechnologyFunction "Case Confirm" (inside E17)
E29. Node "HAPI FHIR Repository" (inside E18)
E30. Node "Data repository" (inside E19)
E31. Artifact "Extracted resources" (inside E29)
E32. Artifact "Patient" (inside E31)
E33. Artifact "Condition" (inside E31)
E34. Artifact "Observation" (inside E31)
E35. TechnologyInterface "Data Extraction Service"
E36. Node "SQL DB"
E37. Node "Kibana" (inside E19)
E38. Artifact "QuestionnaireResponse" (inside E29)
E39. Node "API Service"
E40. Node "POS (API-enabled)"
E41. TechnologyInterface "Data Extraction Service 2"
E42. Artifact "QRs"
E43. TechnologyFunction "De-identification"

Relationships:
R1. Access with accessType=Write from E22 to E23
R2. Realization from E29 to E12
R3. Realization from E19 to E9
R4. Association from E30 to E29
R5. Triggering from E40 to E39
R6. Realization from E39 to E10
R7. Access with accessType=Write from E39 to E42
R8. Access with accessType=Write from E35 to E31
R9. Access with accessType=Write from E35 to E23
R10. Access with accessType=Write from E35 to E42
R11. Flow from E11 to E12
R12. Flow from E10 to E11
R13. Triggering from E21 to E20
R14. Triggering from E21 to E22
R15. Realization from E21 to E10
R16. Access with accessType=Write from E14 to E31
R17. Realization from E14 to E3
R18. Flow from E36 to E30
R19. Realization from E36 to E12
R20. Association from E16 to E36
R21. Realization from E16 to E1
R22. Association from E16 to E29
R23. Access with accessType=Write from E41 to E38
R24. Flow from E41 to E36
R25. Association from E3 to E12
R26. Association from E12 to E1
R27. Association from E12 to E2
R28. Flow from E12 to E13
R29. Association from E17 to E36
R30. Association from E17 to E29
R31. Flow from E13 to E9
