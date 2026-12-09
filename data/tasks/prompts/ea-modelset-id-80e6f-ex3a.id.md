Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 34 elemen dan 40 hubungan.
Judul: ex3a

Elemen:
E1. ApplicationService "RMA Development"
E2. ApplicationService "Business Rule Management"
E3. ApplicationService "Product Lifecycle Management"
E4. ApplicationService "Business Rule Development"
E5. ApplicationService "Automated Underwriting"
E6. ApplicationFunction "RMA Definition"
E7. ApplicationFunction "RMA Execution"
E8. ApplicationService "Policy Administration"
E9. ApplicationInteraction "Define Products"
E10. ApplicationFunction "Product Configuration Definition"
E11. ApplicationFunction "Product Configuration Retrieval & Execution"
E12. ApplicationFunction "Business Rule Execution"
E13. ApplicationService "Claim Processing"
E14. ApplicationCollaboration "Product Definition"
E15. ApplicationFunction "Product Configuration Lifecycle Management"
E16. ApplicationFunction "Business Rule Lifecycle Management"
E17. ApplicationFunction "Product Configuration Management"
E18. ApplicationComponent "AUTO-U"
E19. ApplicationFunction "Business Rule Management"
E20. ApplicationFunction "Business Rule Definition"
E21. ApplicationFunction "Product Configuration Reporting & Analysis"
E22. ApplicationFunction "Business Rule Reporting & Analysis"
E23. ApplicationComponent "P-ADMIN"
E24. ApplicationInterface "Business Rule Execution API"
E25. ApplicationComponent "VERSA-CLAIM"
E26. ApplicationInterface "Product Configuration Retrieval & Execution API"
E27. ApplicationComponent "BRIMS"
E28. ApplicationComponent "P-CONFIG"
E29. ApplicationInterface "Business Rule Management API"
E30. DataObject "Policy"
E31. DataObject "Claim"
E32. DataObject "Production Configuration"
E33. DataObject "RMA Definition"
E34. DataObject "Business Rule Sets"

Hubungan:
R1. Assignment dari E27 ke E19
R2. Assignment dari E27 ke E20
R3. Access dengan accessType=Write dari E27 ke E34
R4. Access dengan accessType=Write dari E27 ke E33
R5. Composition dari E27 ke E24
R6. Composition dari E27 ke E29
R7. Composition dari E19 ke E16
R8. Composition dari E19 ke E22
R9. Flow dari E19 ke E6 "Business Rule Sets"
R10. Flow dari E19 ke E12 "Business Rule Sets"
R11. Realization dari E19 ke E2
R12. Flow dari E20 ke E19 "Business Rules"
R13. Realization dari E20 ke E4
R14. Flow dari E6 ke E7 "RMAs"
R15. Realization dari E6 ke E1
R16. Flow dari E7 ke E12 "Business Rule Sets"
R17. Serving dari E24 ke E28
R18. Serving dari E29 ke E28
R19. Assignment dari E28 ke E17
R20. Access dengan accessType=Write dari E28 ke E32
R21. Access dengan accessType=Read dari E28 ke E34
R22. Composition dari E28 ke E26
R23. Composition dari E17 ke E21
R24. Composition dari E17 ke E15
R25. Flow dari E17 ke E11 "Product Confiugrations"
R26. Flow dari E10 ke E17 "Product Configurations"
R27. Aggregation dari E14 ke E27
R28. Aggregation dari E14 ke E28
R29. Assignment dari E14 ke E9
R30. Realization dari E9 ke E3
R31. Serving dari E26 ke E18
R32. Serving dari E26 ke E25
R33. Serving dari E26 ke E23
R34. Access dengan accessType=Write dari E18 ke E30
R35. Realization dari E18 ke E5
R36. Access dengan accessType=Read dari E23 ke E30
R37. Realization dari E23 ke E8
R38. Access dengan accessType=Write dari E25 ke E31
R39. Access dengan accessType=Read dari E25 ke E30
R40. Realization dari E25 ke E13
