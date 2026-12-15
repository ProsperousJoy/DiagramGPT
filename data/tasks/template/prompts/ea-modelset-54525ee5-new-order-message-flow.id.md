Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 49 elemen dan 26 hubungan.
Judul: New Order Message Flow

Elemen:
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
E11. DataObject "Production schedule revision confirmation" (di dalam E9)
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
E37. DataObject "Production schedule revision" (di dalam E35)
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

Hubungan:
R1. Access dengan accessType=Write dari E22 ke E17
R2. Access dengan accessType=Read dari E22 ke E30
R3. Access dengan accessType=Write dari E21 ke E16
R4. Access dengan accessType=Read dari E21 ke E17
R5. Access dengan accessType=Read dari E21 ke E29
R6. Access dengan accessType=Write dari E21 ke E30
R7. Access dengan accessType=Read dari E23 ke E14
R8. Access dengan accessType=Write dari E23 ke E27
R9. Access dengan accessType=Write dari E24 ke E14
R10. Access dengan accessType=Read dari E24 ke E15
R11. Access dengan accessType=Write dari E24 ke E28
R12. Access dengan accessType=Read dari E24 ke E27
R13. Access dengan accessType=Write dari E20 ke E15
R14. Access dengan accessType=Write dari E20 ke E29
R15. Access dengan accessType=Read dari E20 ke E16
R16. Access dengan accessType=Read dari E20 ke E28
R17. Realization dari E35 ke E29
R18. Association dari E41 ke E42
R19. Composition dari E42 ke E47
R20. Composition dari E42 ke E48
R21. Composition dari E32 ke E25
R22. Association dari E32 ke E33
R23. Association dari E26 ke E36
R24. Aggregation dari E33 ke E36
R25. Aggregation dari E33 ke E26
R26. Realization dari E9 ke E16
