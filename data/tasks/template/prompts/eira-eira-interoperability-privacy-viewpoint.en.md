Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 43 elements and 33 relationships.
Title: Interoperability Privacy viewpoint

Elements:
E1. Container "Legal View"
E2. Container "EIF Underlying Principles View"
E3. CourseOfAction "Public Policy" (inside E1)
E4. BusinessObject "Binding Instrument" (inside E1)
E5. Principle "EIF Principle" (inside E2)
E6. Principle "Security and privacy" (inside E2)
E7. Container "Organisational View"
E8. Stakeholder "Organisation" (inside E7)
E9. BusinessObject "Information" (inside E7)
E10. Stakeholder "Individual" (inside E7)
E11. BusinessRole "Digital Public Service Delivery Provider" (inside E7)
E12. Stakeholder "Public Administration" (inside E7)
E13. BusinessObject "Privacy Framework" (inside E7)
E14. Stakeholder "Business" (inside E7)
E15. BusinessRole "Digital Public Service Delivery Consumer" (inside E7)
E16. BusinessService "Digital Public Service" (inside E7)
E17. BusinessRole "Data Owner" (inside E7)
E18. Container "Semantic View"
E19. DataObject "Data Set" (inside E18)
E20. DataObject "Ontology" (inside E18)
E21. DataObject "Data Mapping" (inside E18)
E22. BusinessObject "Data Policy" (inside E18)
E23. DataObject "Virtual DataSet" (inside E18)
E24. DataObject "Data" (inside E18)
E25. Container "Technical View"
E26. Container "Data Management Enablers" (inside E25)
E27. Container "Privacy Enablers" (inside E25)
E28. ApplicationService "Data Extraction, Transformation, and Loading Service" (inside E26)
E29. ApplicationService "Data Quality Service" (inside E26)
E30. ApplicationService "Data Publication Service" (inside E26)
E31. ApplicationService "e-Archiving Service" (inside E26)
E32. ApplicationService "Metadata Management Service" (inside E26)
E33. ApplicationService "Data Exchange Service" (inside E26)
E34. ApplicationService "Privacy Service" (inside E27)
E35. ApplicationService "Data Management Service" (inside E26)
E36. ApplicationComponent "Data Extraction, Transformation, and Loading Component" (inside E26)
E37. ApplicationComponent "Data Quality Component" (inside E26)
E38. ApplicationComponent "Data Publication Component" (inside E26)
E39. ApplicationComponent "e-Archiving Component" (inside E26)
E40. ApplicationComponent "Metadata Management Component" (inside E26)
E41. ApplicationComponent "Data Exchange Component" (inside E26)
E42. ApplicationComponent "Privacy Component" (inside E27)
E43. ApplicationComponent "Data Management Component" (inside E26)

Relationships:
R1. Specialization from E6 to E5
R2. Realization from E4 to E3
R3. Association from E9 to E10 "is associated to"
R4. Association from E13 to E22 "implements"
R5. Association from E13 to E16 "applies to"
R6. Assignment from E17 to E16
R7. Serving from E16 to E15 "serves"
R8. Specialization from E14 to E8
R9. Specialization from E12 to E8
R10. Association from E8 to E9 "accesses"
R11. Assignment from E15 to E10
R12. Assignment from E11 to E16 "provides"
R13. Aggregation from E19 to E24
R14. Association from E22 to E24 "is subject to"
R15. Aggregation from E20 to E24
R16. Aggregation from E21 to E24
R17. Composition from E23 to E19
R18. Access with accessType=Write from E28 to E24
R19. Access with accessType=Write from E29 to E24
R20. Realization from E36 to E28
R21. Realization from E37 to E29
R22. Access with accessType=Write from E30 to E24
R23. Realization from E38 to E30
R24. Realization from E39 to E31
R25. Access with accessType=Write from E31 to E24
R26. Access with accessType=Write from E32 to E24
R27. Realization from E40 to E32
R28. Realization from E41 to E33
R29. Access with accessType=Write from E33 to E24
R30. Access with accessType=Write from E35 to E24
R31. Realization from E43 to E35
R32. Access with accessType=Write from E34 to E24
R33. Realization from E42 to E34
