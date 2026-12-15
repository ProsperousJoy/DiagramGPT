Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 37 elemen dan 13 hubungan.
Judul: 07 ArchiMetal's CRM Vision

Elemen:
E1. BusinessService "Metal Products and Services"
E2. BusinessActor "Customer"
E3. BusinessObject "L1 Sales Pipeline"
E4. BusinessFunction "L1 ArchiMetal Operations"
E5. BusinessObject "L1 Customer Information"
E6. BusinessObject "L2 Profile" (di dalam E5)
E7. BusinessObject "L2 Contact" (di dalam E3)
E8. BusinessFunction "L2 Finance" (di dalam E4)
E9. BusinessFunction "L2 Marketing" (di dalam E4)
E10. BusinessFunction "L2 Service" (di dalam E4)
E11. BusinessObject "L2 Lead" (di dalam E3)
E12. BusinessObject "L2 Transaction History" (di dalam E5)
E13. BusinessFunction "L2 Production" (di dalam E4)
E14. BusinessFunction "L2 Sales" (di dalam E4)
E15. BusinessFunction "L2 Logistics" (di dalam E4)
E16. BusinessObject "L2 Credit Profile" (di dalam E5)
E17. BusinessObject "L2 Opportunity" (di dalam E3)
E18. BusinessObject "L2 Interaction History" (di dalam E5)
E19. BusinessObject "L2 Deal" (di dalam E3)
E20. BusinessActor "Supply Partner"
E21. BusinessActor "Transporation Partner"
E22. BusinessObject "L2 Contract" (di dalam E5)
E23. ApplicationService "L1 CRM"
E24. BusinessObject "L2 Order Status" (di dalam E5)
E25. ApplicationService "L2 Customer Data Mgmt" (di dalam E23)
E26. ApplicationService "L2 Sales Pipeline Mgmt" (di dalam E23)
E27. ApplicationService "L2 Social Interaction" (di dalam E23)
E28. ApplicationService "L2 Order Status Mgmt" (di dalam E23)
E29. ApplicationService "L2 Quoting" (di dalam E23)
E30. ApplicationService "L2 Query" (di dalam E23)
E31. ApplicationService "L2 Analytics" (di dalam E23)
E32. ApplicationService "L2 Reporting" (di dalam E23)
E33. ApplicationComponent "Integrated Customer-Centric Solution"
E34. ApplicationComponent "BI Toolset" (di dalam E33)
E35. ApplicationComponent "CRM" (di dalam E33)
E36. ApplicationComponent "ERP" (di dalam E33)
E37. DataObject "CRM Databases"

Hubungan:
R1. Association dari E2 ke E1
R2. Association dari E20 ke E13
R3. Association dari E21 ke E15
R4. Realization dari E4 ke E1
R5. Association dari E4 ke E5
R6. Association dari E4 ke E3
R7. Serving dari E23 ke E4
R8. Realization dari E33 ke E23
R9. Association dari E34 ke E35
R10. Association dari E35 ke E36
R11. Access dengan accessType=Access dari E35 ke E37
R12. Realization dari E37 ke E3
R13. Realization dari E37 ke E5
