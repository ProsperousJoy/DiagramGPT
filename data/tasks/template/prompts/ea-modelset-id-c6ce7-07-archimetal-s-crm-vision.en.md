Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 37 elements and 13 relationships.
Title: 07 ArchiMetal's CRM Vision

Elements:
E1. BusinessService "Metal Products and Services"
E2. BusinessActor "Customer"
E3. BusinessObject "L1 Sales Pipeline"
E4. BusinessFunction "L1 ArchiMetal Operations"
E5. BusinessObject "L1 Customer Information"
E6. BusinessObject "L2 Profile" (inside E5)
E7. BusinessObject "L2 Contact" (inside E3)
E8. BusinessFunction "L2 Finance" (inside E4)
E9. BusinessFunction "L2 Marketing" (inside E4)
E10. BusinessFunction "L2 Service" (inside E4)
E11. BusinessObject "L2 Lead" (inside E3)
E12. BusinessObject "L2 Transaction History" (inside E5)
E13. BusinessFunction "L2 Production" (inside E4)
E14. BusinessFunction "L2 Sales" (inside E4)
E15. BusinessFunction "L2 Logistics" (inside E4)
E16. BusinessObject "L2 Credit Profile" (inside E5)
E17. BusinessObject "L2 Opportunity" (inside E3)
E18. BusinessObject "L2 Interaction History" (inside E5)
E19. BusinessObject "L2 Deal" (inside E3)
E20. BusinessActor "Supply Partner"
E21. BusinessActor "Transporation Partner"
E22. BusinessObject "L2 Contract" (inside E5)
E23. ApplicationService "L1 CRM"
E24. BusinessObject "L2 Order Status" (inside E5)
E25. ApplicationService "L2 Customer Data Mgmt" (inside E23)
E26. ApplicationService "L2 Sales Pipeline Mgmt" (inside E23)
E27. ApplicationService "L2 Social Interaction" (inside E23)
E28. ApplicationService "L2 Order Status Mgmt" (inside E23)
E29. ApplicationService "L2 Quoting" (inside E23)
E30. ApplicationService "L2 Query" (inside E23)
E31. ApplicationService "L2 Analytics" (inside E23)
E32. ApplicationService "L2 Reporting" (inside E23)
E33. ApplicationComponent "Integrated Customer-Centric Solution"
E34. ApplicationComponent "BI Toolset" (inside E33)
E35. ApplicationComponent "CRM" (inside E33)
E36. ApplicationComponent "ERP" (inside E33)
E37. DataObject "CRM Databases"

Relationships:
R1. Association from E2 to E1
R2. Association from E20 to E13
R3. Association from E21 to E15
R4. Realization from E4 to E1
R5. Association from E4 to E5
R6. Association from E4 to E3
R7. Serving from E23 to E4
R8. Realization from E33 to E23
R9. Association from E34 to E35
R10. Association from E35 to E36
R11. Access with accessType=Access from E35 to E37
R12. Realization from E37 to E3
R13. Realization from E37 to E5
