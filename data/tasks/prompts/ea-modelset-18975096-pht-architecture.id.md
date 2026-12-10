Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 41 elemen dan 36 hubungan.
Judul: PHT architecture

Elemen:
E1. Product "Data Station"
E2. Product "Data Train"
E3. ApplicationComponent "Data Station" (di dalam E1)
E4. ApplicationComponent "Train Yard" (di dalam E3)
E5. ApplicationComponent "FAIR Data Search Engine" (di dalam E3)
E6. ApplicationInteraction "Data Discovery Interaction"
E7. ApplicationInterface "Data Discovery Interface" (di dalam E2)
E8. ApplicationService "Data Discovery Service" (di dalam E2)
E9. ApplicationInterface "Findability Interface" (di dalam E3)
E10. ApplicationComponent "Train Validator" (di dalam E4)
E11. ApplicationComponent "Train Platform" (di dalam E4)
E12. ApplicationComponent "Gateway Metadata Index" (di dalam E5)
E13. ApplicationComponent "Data Services" (di dalam E3)
E14. DataObject "Train Metadata" (di dalam E2)
E15. ApplicationService "Data Connection Service" (di dalam E13)
E16. ApplicationService "Personal Data Beacon" (di dalam E13)
E17. DataObject "Data Station Metadata" (di dalam E3)
E18. ApplicationInterface "Data Connection Interface" (di dalam E3)
E19. ApplicationInterface "Personal Data Beacon Interface" (di dalam E3)
E20. Product "Station Directory"
E21. ApplicationComponent "Station Directory" (di dalam E20)
E22. BusinessActor "Person"
E23. ApplicationService "Metadata harverster service" (di dalam E21)
E24. ApplicationInteraction "Personal Data Connection Interaction"
E25. ApplicationInteraction "Personal Data Beacon Interaction"
E26. Product "Data Gateway"
E27. Product "Data Gateway"
E28. ApplicationInterface "Data Procurement Interface" (di dalam E26)
E29. ApplicationService "Gateway Storage Service" (di dalam E27)
E30. ApplicationService "Gateway Data Access Service" (di dalam E27)
E31. ApplicationService "Gateway Metadata Service" (di dalam E27)
E32. ApplicationService "Consent Serivce" (di dalam E26)
E33. ApplicationService "Data Procurement Service" (di dalam E26)
E34. ApplicationFunction "Data Procurement Function" (di dalam E26)
E35. Product "Data Bank"
E36. ApplicationFunction "Data Storage Function" (di dalam E35)
E37. ApplicationFunction "Data Access Function" (di dalam E35)
E38. ApplicationFunction "Data Metadata Function" (di dalam E35)
E39. ApplicationFunction "Data Logging Function" (di dalam E26)
E40. ApplicationFunction "Data Logging Function" (di dalam E37)
E41. DataObject "Data Metadata" (di dalam E35)

Hubungan:
R1. Association dari E27 ke E1 "connectsTo"
R2. Association dari E27 ke E35
R3. Serving dari E29 ke E33
R4. Serving dari E29 ke E30
R5. Serving dari E29 ke E31
R6. Serving dari E30 ke E31
R7. Serving dari E30 ke E16
R8. Serving dari E31 ke E12
R9. Aggregation dari E1 ke E27
R10. Serving dari E5 ke E9
R11. Access dengan accessType=Write dari E9 ke E17
R12. Serving dari E16 ke E19
R13. Serving dari E15 ke E18
R14. Association dari E19 ke E25
R15. Flow dari E10 ke E11
R16. Serving dari E8 ke E7
R17. Access dengan accessType=Write dari E7 ke E14
R18. Association dari E7 ke E6
R19. Association dari E24 ke E28
R20. Association dari E24 ke E18
R21. Association dari E6 ke E9
R22. Specialization dari E26 ke E27
R23. Association dari E26 ke E22 "relatedTo"
R24. Serving dari E33 ke E28
R25. Association dari E28 ke E25
R26. Realization dari E34 ke E33
R27. Association dari E39 ke E40
R28. Serving dari E36 ke E38
R29. Serving dari E36 ke E37
R30. Serving dari E36 ke E34
R31. Realization dari E36 ke E29
R32. Serving dari E37 ke E38
R33. Realization dari E37 ke E30
R34. Access dengan accessType=Write dari E38 ke E41
R35. Realization dari E38 ke E31
R36. Association dari E23 ke E6
