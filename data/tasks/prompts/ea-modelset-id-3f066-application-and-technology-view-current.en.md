Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 41 elements and 26 relationships.
Title: Application and Technology view - current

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
E13. Node "De-identification service"
E14. Node "OpenHIM"
E15. Node "Web UI"
E16. Node "Case Indexing and Matching"
E17. Node "HAPI"
E18. Node "ELK"
E19. Node "POS"
E20. Node "Pull Adapter"
E21. Node "Mediator" (inside E14)
E22. Artifact "QRs" (inside E14)
E23. TechnologyFunction "Match" (inside E15)
E24. TechnologyFunction "Merge" (inside E15)
E25. TechnologyFunction "Case Finding" (inside E16)
E26. TechnologyFunction "Case Screening" (inside E16)
E27. TechnologyFunction "Case Confirm" (inside E16)
E28. Node "HAPI FHIR Repository" (inside E17)
E29. Node "Data repository" (inside E18)
E30. Artifact "Extracted resources" (inside E28)
E31. Artifact "Patient" (inside E30)
E32. Artifact "Condition" (inside E30)
E33. Artifact "Observation" (inside E30)
E34. TechnologyInterface "Data Extraction Service"
E35. Node "SQL DB"
E36. Node "Kibana" (inside E18)
E37. Artifact "QuestionnaireResponse" (inside E28)
E38. Node "API Service"
E39. Node "POS (API-enabled)"
E40. TechnologyInterface "Data Extraction Service 2"
E41. Artifact "QRs"

Relationships:
R1. Access with accessType=Write from E21 to E22
R2. Realization from E28 to E12
R3. Realization from E18 to E9
R4. Triggering from E39 to E38
R5. Access with accessType=Write from E38 to E41
R6. Realization from E38 to E10
R7. Access with accessType=Write from E34 to E22
R8. Access with accessType=Write from E34 to E41
R9. Access with accessType=Write from E34 to E30
R10. Flow from E11 to E12
R11. Flow from E10 to E11
R12. Triggering from E20 to E19
R13. Triggering from E20 to E21
R14. Realization from E20 to E10
R15. Access with accessType=Write from E13 to E30
R16. Realization from E13 to E3
R17. Flow from E35 to E29
R18. Realization from E35 to E12
R19. Realization from E15 to E1
R20. Association from E15 to E35
R21. Flow from E40 to E35
R22. Access with accessType=Write from E40 to E37
R23. Association from E3 to E12
R24. Association from E12 to E1
R25. Association from E12 to E2
R26. Association from E16 to E35
