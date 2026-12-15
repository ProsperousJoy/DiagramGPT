Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 38 elemen dan 13 hubungan.
Judul: Vision

Elemen:
E1. Label "ArchiMetal CRM Vision"
E2. BusinessActor "Customer"
E3. BusinessService "Metal Products and Services"
E4. BusinessObject "Sales Pipeline"
E5. BusinessFunction "ArchiMetal operations"
E6. BusinessObject "Customer Information"
E7. BusinessFunction "Marketing" (di dalam E5)
E8. BusinessFunction "Finance" (di dalam E5)
E9. BusinessFunction "Sales" (di dalam E5)
E10. BusinessObject "Profile" (di dalam E6)
E11. BusinessObject "Contact" (di dalam E4)
E12. BusinessObject "Transaction History" (di dalam E6)
E13. BusinessFunction "Production" (di dalam E5)
E14. BusinessFunction "Service" (di dalam E5)
E15. BusinessFunction "Logistics" (di dalam E5)
E16. BusinessObject "Lead" (di dalam E4)
E17. BusinessObject "Credit profile" (di dalam E6)
E18. BusinessObject "Opportunity" (di dalam E4)
E19. BusinessObject "Interaction history" (di dalam E6)
E20. BusinessActor "Supply partner"
E21. BusinessActor "Transportation partner"
E22. BusinessObject "Deal" (di dalam E4)
E23. BusinessObject "Contract" (di dalam E6)
E24. BusinessObject "Order Status" (di dalam E6)
E25. ApplicationService "CRM"
E26. ApplicationService "Customer data mgmt" (di dalam E25)
E27. ApplicationService "Sales pipeline mgmt" (di dalam E25)
E28. ApplicationService "Social interaction" (di dalam E25)
E29. ApplicationService "Order status mgt" (di dalam E25)
E30. ApplicationService "Quoting" (di dalam E25)
E31. ApplicationService "Query" (di dalam E25)
E32. ApplicationService "Analytics" (di dalam E25)
E33. ApplicationService "Reporting" (di dalam E25)
E34. ApplicationComponent "Integrated customer-centric solution"
E35. ApplicationComponent "BI toolset" (di dalam E34)
E36. ApplicationComponent "CRM" (di dalam E34)
E37. ApplicationComponent "ERP" (di dalam E34)
E38. DataObject "CRM database"

Hubungan:
R1. Realization dari E34 ke E25
R2. Association dari E36 ke E37
R3. Association dari E36 ke E35
R4. Access dengan accessType=Write dari E36 ke E38
R5. Serving dari E25 ke E5
R6. Association dari E38 ke E6
R7. Association dari E38 ke E4
R8. Realization dari E5 ke E3
R9. Access dengan accessType=Write dari E5 ke E6
R10. Access dengan accessType=Write dari E5 ke E4
R11. Association dari E15 ke E21
R12. Association dari E13 ke E20
R13. Serving dari E3 ke E2
