Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 34 elements and 40 relationships.
Title: ex3a

Elements:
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

Relationships:
R1. Assignment from E27 to E19
R2. Assignment from E27 to E20
R3. Access with accessType=Write from E27 to E34
R4. Access with accessType=Write from E27 to E33
R5. Composition from E27 to E24
R6. Composition from E27 to E29
R7. Composition from E19 to E16
R8. Composition from E19 to E22
R9. Flow from E19 to E6 "Business Rule Sets"
R10. Flow from E19 to E12 "Business Rule Sets"
R11. Realization from E19 to E2
R12. Flow from E20 to E19 "Business Rules"
R13. Realization from E20 to E4
R14. Flow from E6 to E7 "RMAs"
R15. Realization from E6 to E1
R16. Flow from E7 to E12 "Business Rule Sets"
R17. Serving from E24 to E28
R18. Serving from E29 to E28
R19. Assignment from E28 to E17
R20. Access with accessType=Write from E28 to E32
R21. Access with accessType=Read from E28 to E34
R22. Composition from E28 to E26
R23. Composition from E17 to E21
R24. Composition from E17 to E15
R25. Flow from E17 to E11 "Product Confiugrations"
R26. Flow from E10 to E17 "Product Configurations"
R27. Aggregation from E14 to E27
R28. Aggregation from E14 to E28
R29. Assignment from E14 to E9
R30. Realization from E9 to E3
R31. Serving from E26 to E18
R32. Serving from E26 to E25
R33. Serving from E26 to E23
R34. Access with accessType=Write from E18 to E30
R35. Realization from E18 to E5
R36. Access with accessType=Read from E23 to E30
R37. Realization from E23 to E8
R38. Access with accessType=Write from E25 to E31
R39. Access with accessType=Read from E25 to E30
R40. Realization from E25 to E13
