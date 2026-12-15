Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 41 elements and 36 relationships.
Title: PHT architecture

Elements:
E1. Product "Data Station"
E2. Product "Data Train"
E3. ApplicationComponent "Data Station" (inside E1)
E4. ApplicationComponent "Train Yard" (inside E3)
E5. ApplicationComponent "FAIR Data Search Engine" (inside E3)
E6. ApplicationInteraction "Data Discovery Interaction"
E7. ApplicationInterface "Data Discovery Interface" (inside E2)
E8. ApplicationService "Data Discovery Service" (inside E2)
E9. ApplicationInterface "Findability Interface" (inside E3)
E10. ApplicationComponent "Train Validator" (inside E4)
E11. ApplicationComponent "Train Platform" (inside E4)
E12. ApplicationComponent "Gateway Metadata Index" (inside E5)
E13. ApplicationComponent "Data Services" (inside E3)
E14. DataObject "Train Metadata" (inside E2)
E15. ApplicationService "Data Connection Service" (inside E13)
E16. ApplicationService "Personal Data Beacon" (inside E13)
E17. DataObject "Data Station Metadata" (inside E3)
E18. ApplicationInterface "Data Connection Interface" (inside E3)
E19. ApplicationInterface "Personal Data Beacon Interface" (inside E3)
E20. Product "Station Directory"
E21. ApplicationComponent "Station Directory" (inside E20)
E22. BusinessActor "Person"
E23. ApplicationService "Metadata harverster service" (inside E21)
E24. ApplicationInteraction "Personal Data Connection Interaction"
E25. ApplicationInteraction "Personal Data Beacon Interaction"
E26. Product "Data Gateway"
E27. Product "Data Gateway"
E28. ApplicationInterface "Data Procurement Interface" (inside E26)
E29. ApplicationService "Gateway Storage Service" (inside E27)
E30. ApplicationService "Gateway Data Access Service" (inside E27)
E31. ApplicationService "Gateway Metadata Service" (inside E27)
E32. ApplicationService "Consent Serivce" (inside E26)
E33. ApplicationService "Data Procurement Service" (inside E26)
E34. ApplicationFunction "Data Procurement Function" (inside E26)
E35. Product "Data Bank"
E36. ApplicationFunction "Data Storage Function" (inside E35)
E37. ApplicationFunction "Data Access Function" (inside E35)
E38. ApplicationFunction "Data Metadata Function" (inside E35)
E39. ApplicationFunction "Data Logging Function" (inside E26)
E40. ApplicationFunction "Data Logging Function" (inside E37)
E41. DataObject "Data Metadata" (inside E35)

Relationships:
R1. Association from E27 to E1 "connectsTo"
R2. Association from E27 to E35
R3. Serving from E29 to E33
R4. Serving from E29 to E30
R5. Serving from E29 to E31
R6. Serving from E30 to E31
R7. Serving from E30 to E16
R8. Serving from E31 to E12
R9. Aggregation from E1 to E27
R10. Serving from E5 to E9
R11. Access with accessType=Write from E9 to E17
R12. Serving from E16 to E19
R13. Serving from E15 to E18
R14. Association from E19 to E25
R15. Flow from E10 to E11
R16. Serving from E8 to E7
R17. Access with accessType=Write from E7 to E14
R18. Association from E7 to E6
R19. Association from E24 to E28
R20. Association from E24 to E18
R21. Association from E6 to E9
R22. Specialization from E26 to E27
R23. Association from E26 to E22 "relatedTo"
R24. Serving from E33 to E28
R25. Association from E28 to E25
R26. Realization from E34 to E33
R27. Association from E39 to E40
R28. Serving from E36 to E38
R29. Serving from E36 to E37
R30. Serving from E36 to E34
R31. Realization from E36 to E29
R32. Serving from E37 to E38
R33. Realization from E37 to E30
R34. Access with accessType=Write from E38 to E41
R35. Realization from E38 to E31
R36. Association from E23 to E6
