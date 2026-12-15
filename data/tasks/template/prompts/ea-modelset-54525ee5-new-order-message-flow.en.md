Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 49 elements and 26 relationships.
Title: New Order Message Flow

Elements:
E1. Label "Scenario: Large, urgent customer order triggers production schedule change"
E2. BusinessProcess "Evaluate credit"
E3. BusinessActor "Manufacturing planner"
E4. BusinessActor "Logistics planner"
E5. BusinessProcess "Develop approved proposal"
E6. BusinessProcess "Present proposal"
E7. BusinessProcess "Reprice old order"
E8. BusinessProcess "Plan manufacturing"
E9. DataObject "Verb: CONFIRM"
E10. Label "Messages defined in part 5"
E11. DataObject "Production schedule revision confirmation" (inside E9)
E12. BusinessActor "Head of manufacturing"
E13. BusinessActor "Head of sales"
E14. BusinessObject "Order Status"
E15. BusinessObject "Schedule Confirmation (Global)"
E16. BusinessObject "Schedule Confirmation (Local)"
E17. BusinessObject "Production Confirmation"
E18. BusinessObject "Accepted proposal"
E19. ApplicationCollaboration "Manufacturing execution systems"
E20. BusinessFunction "Enterprise: Production Scheduling (Global)"
E21. BusinessFunction "Control: Production Scheduling (Local)"
E22. BusinessFunction "Control: Production Control"
E23. BusinessFunction "Enterprise: Marketing & Sales"
E24. BusinessFunction "Enterprise: Order Processing"
E25. BusinessActor "Purchasing agent"
E26. BusinessObject "New Order"
E27. BusinessObject "Order"
E28. BusinessObject "Production Requirement"
E29. BusinessObject "Production Schedule Update (Site/Area-Specific)"
E30. BusinessObject "Production Schedule (Cell/Unit/Line-Specific)"
E31. BusinessActor "Business actor (4)"
E32. BusinessActor "ArchiBuilder"
E33. BusinessObject "Order History"
E34. Label "Add feedback loop: Communication from contol to enterprise, e.g. order status. See part 5, page 30, Figure 9 Also part 5, page 94, Table 25"
E35. DataObject "Verb: SYNC CHANGE"
E36. BusinessObject "Cancelled Order"
E37. DataObject "Production schedule revision" (inside E35)
E38. BusinessActor "Manufacturing engineer"
E39. DataObject "Data object (2)"
E40. DataObject "Data object"
E41. ApplicationComponent "CRM"
E42. ApplicationComponent "ERP"
E43. BusinessProcess "Prepare production line"
E44. BusinessActor "Transportation company"
E45. DataObject "Data object (3)"
E46. DataObject "Data object (4)"
E47. ApplicationComponent "Logistics module"
E48. ApplicationComponent "Planning Module"
E49. BusinessObject "Change order"

Relationships:
R1. Access with accessType=Write from E22 to E17
R2. Access with accessType=Read from E22 to E30
R3. Access with accessType=Write from E21 to E16
R4. Access with accessType=Read from E21 to E17
R5. Access with accessType=Read from E21 to E29
R6. Access with accessType=Write from E21 to E30
R7. Access with accessType=Read from E23 to E14
R8. Access with accessType=Write from E23 to E27
R9. Access with accessType=Write from E24 to E14
R10. Access with accessType=Read from E24 to E15
R11. Access with accessType=Write from E24 to E28
R12. Access with accessType=Read from E24 to E27
R13. Access with accessType=Write from E20 to E15
R14. Access with accessType=Write from E20 to E29
R15. Access with accessType=Read from E20 to E16
R16. Access with accessType=Read from E20 to E28
R17. Realization from E35 to E29
R18. Association from E41 to E42
R19. Composition from E42 to E47
R20. Composition from E42 to E48
R21. Composition from E32 to E25
R22. Association from E32 to E33
R23. Association from E26 to E36
R24. Aggregation from E33 to E36
R25. Aggregation from E33 to E26
R26. Realization from E9 to E16
