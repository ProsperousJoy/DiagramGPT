Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 43 elemen dan 33 hubungan.
Judul: Interoperability Privacy viewpoint

Elemen:
E1. Container "Legal View"
E2. Container "EIF Underlying Principles View"
E3. CourseOfAction "Public Policy" (di dalam E1)
E4. BusinessObject "Binding Instrument" (di dalam E1)
E5. Principle "EIF Principle" (di dalam E2)
E6. Principle "Security and privacy" (di dalam E2)
E7. Container "Organisational View"
E8. Stakeholder "Organisation" (di dalam E7)
E9. BusinessObject "Information" (di dalam E7)
E10. Stakeholder "Individual" (di dalam E7)
E11. BusinessRole "Digital Public Service Delivery Provider" (di dalam E7)
E12. Stakeholder "Public Administration" (di dalam E7)
E13. BusinessObject "Privacy Framework" (di dalam E7)
E14. Stakeholder "Business" (di dalam E7)
E15. BusinessRole "Digital Public Service Delivery Consumer" (di dalam E7)
E16. BusinessService "Digital Public Service" (di dalam E7)
E17. BusinessRole "Data Owner" (di dalam E7)
E18. Container "Semantic View"
E19. DataObject "Data Set" (di dalam E18)
E20. DataObject "Ontology" (di dalam E18)
E21. DataObject "Data Mapping" (di dalam E18)
E22. BusinessObject "Data Policy" (di dalam E18)
E23. DataObject "Virtual DataSet" (di dalam E18)
E24. DataObject "Data" (di dalam E18)
E25. Container "Technical View"
E26. Container "Data Management Enablers" (di dalam E25)
E27. Container "Privacy Enablers" (di dalam E25)
E28. ApplicationService "Data Extraction, Transformation, and Loading Service" (di dalam E26)
E29. ApplicationService "Data Quality Service" (di dalam E26)
E30. ApplicationService "Data Publication Service" (di dalam E26)
E31. ApplicationService "e-Archiving Service" (di dalam E26)
E32. ApplicationService "Metadata Management Service" (di dalam E26)
E33. ApplicationService "Data Exchange Service" (di dalam E26)
E34. ApplicationService "Privacy Service" (di dalam E27)
E35. ApplicationService "Data Management Service" (di dalam E26)
E36. ApplicationComponent "Data Extraction, Transformation, and Loading Component" (di dalam E26)
E37. ApplicationComponent "Data Quality Component" (di dalam E26)
E38. ApplicationComponent "Data Publication Component" (di dalam E26)
E39. ApplicationComponent "e-Archiving Component" (di dalam E26)
E40. ApplicationComponent "Metadata Management Component" (di dalam E26)
E41. ApplicationComponent "Data Exchange Component" (di dalam E26)
E42. ApplicationComponent "Privacy Component" (di dalam E27)
E43. ApplicationComponent "Data Management Component" (di dalam E26)

Hubungan:
R1. Specialization dari E6 ke E5
R2. Realization dari E4 ke E3
R3. Association dari E9 ke E10 "is associated to"
R4. Association dari E13 ke E22 "implements"
R5. Association dari E13 ke E16 "applies to"
R6. Assignment dari E17 ke E16
R7. Serving dari E16 ke E15 "serves"
R8. Specialization dari E14 ke E8
R9. Specialization dari E12 ke E8
R10. Association dari E8 ke E9 "accesses"
R11. Assignment dari E15 ke E10
R12. Assignment dari E11 ke E16 "provides"
R13. Aggregation dari E19 ke E24
R14. Association dari E22 ke E24 "is subject to"
R15. Aggregation dari E20 ke E24
R16. Aggregation dari E21 ke E24
R17. Composition dari E23 ke E19
R18. Access dengan accessType=Write dari E28 ke E24
R19. Access dengan accessType=Write dari E29 ke E24
R20. Realization dari E36 ke E28
R21. Realization dari E37 ke E29
R22. Access dengan accessType=Write dari E30 ke E24
R23. Realization dari E38 ke E30
R24. Realization dari E39 ke E31
R25. Access dengan accessType=Write dari E31 ke E24
R26. Access dengan accessType=Write dari E32 ke E24
R27. Realization dari E40 ke E32
R28. Realization dari E41 ke E33
R29. Access dengan accessType=Write dari E33 ke E24
R30. Access dengan accessType=Write dari E35 ke E24
R31. Realization dari E43 ke E35
R32. Access dengan accessType=Write dari E34 ke E24
R33. Realization dari E42 ke E34
