Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 38 elements and 13 relationships.
Title: Vision

Elements:
E1. Label "ArchiMetal CRM Vision"
E2. BusinessActor "Customer"
E3. BusinessService "Metal Products and Services"
E4. BusinessObject "Sales Pipeline"
E5. BusinessFunction "ArchiMetal operations"
E6. BusinessObject "Customer Information"
E7. BusinessFunction "Marketing" (inside E5)
E8. BusinessFunction "Finance" (inside E5)
E9. BusinessFunction "Sales" (inside E5)
E10. BusinessObject "Profile" (inside E6)
E11. BusinessObject "Contact" (inside E4)
E12. BusinessObject "Transaction History" (inside E6)
E13. BusinessFunction "Production" (inside E5)
E14. BusinessFunction "Service" (inside E5)
E15. BusinessFunction "Logistics" (inside E5)
E16. BusinessObject "Lead" (inside E4)
E17. BusinessObject "Credit profile" (inside E6)
E18. BusinessObject "Opportunity" (inside E4)
E19. BusinessObject "Interaction history" (inside E6)
E20. BusinessActor "Supply partner"
E21. BusinessActor "Transportation partner"
E22. BusinessObject "Deal" (inside E4)
E23. BusinessObject "Contract" (inside E6)
E24. BusinessObject "Order Status" (inside E6)
E25. ApplicationService "CRM"
E26. ApplicationService "Customer data mgmt" (inside E25)
E27. ApplicationService "Sales pipeline mgmt" (inside E25)
E28. ApplicationService "Social interaction" (inside E25)
E29. ApplicationService "Order status mgt" (inside E25)
E30. ApplicationService "Quoting" (inside E25)
E31. ApplicationService "Query" (inside E25)
E32. ApplicationService "Analytics" (inside E25)
E33. ApplicationService "Reporting" (inside E25)
E34. ApplicationComponent "Integrated customer-centric solution"
E35. ApplicationComponent "BI toolset" (inside E34)
E36. ApplicationComponent "CRM" (inside E34)
E37. ApplicationComponent "ERP" (inside E34)
E38. DataObject "CRM database"

Relationships:
R1. Realization from E34 to E25
R2. Association from E36 to E37
R3. Association from E36 to E35
R4. Access with accessType=Write from E36 to E38
R5. Serving from E25 to E5
R6. Association from E38 to E6
R7. Association from E38 to E4
R8. Realization from E5 to E3
R9. Access with accessType=Write from E5 to E6
R10. Access with accessType=Write from E5 to E4
R11. Association from E15 to E21
R12. Association from E13 to E20
R13. Serving from E3 to E2
