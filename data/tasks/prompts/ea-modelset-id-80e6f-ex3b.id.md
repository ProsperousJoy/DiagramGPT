Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 46 elemen dan 58 hubungan.
Judul: ex3b

Elemen:
E1. BusinessRole "Chief Actuary"
E2. BusinessRole "Director of Claims Processing"
E3. BusinessRole "Director of Customer Service"
E4. BusinessRole "Director of Underwriting"
E5. BusinessRole "Chief Operating Officer"
E6. BusinessRole "Chief Executive Officer"
E7. BusinessRole "Actuary"
E8. BusinessRole "Chief Financial Officer"
E9. BusinessRole "Market Researcher"
E10. BusinessCollaboration "R&D Task Force"
E11. BusinessCollaboration "R&D Review Board"
E12. BusinessCollaboration "Executive Committee"
E13. BusinessRole "Director of Product Management"
E14. BusinessFunction "Operational Analysis and Planning"
E15. BusinessRole "Chief Marketing Officer"
E16. BusinessRole "Product Planner"
E17. BusinessEvent "Unanticipated Business Condition"
E18. BusinessProcess "Request Off-Cycle Product Review"
E19. BusinessProcess "Recommend Changes to Product Portfolio"
E20. BusinessProcess "Review Analysis and Recommendation"
E21. BusinessProcess "Simulate and Refine Recommendation"
E22. BusinessProcess "Go-No-Go Decision"
E23. BusinessProcess "Plan Product Introduction"
E24. OrJunction "Junction"
E25. OrJunction "Junction"
E26. BusinessEvent "Annual Product Review Cycle Begins"
E27. BusinessObject "Final Recommendatin"
E28. BusinessObject "Initial Recommendation"
E29. ApplicationService "Product Simulation"
E30. BusinessEvent "Strategic Product Development Effort Begins"
E31. ApplicationService "Business Intelligence"
E32. ApplicationCollaboration "Simulation Environment"
E33. BusinessObject "Corporate Strategy"
E34. ApplicationComponent "Business Analytics Suite"
E35. ApplicationComponent "BRIMS"
E36. ApplicationComponent "P-CONFIG"
E37. ApplicationComponent "SIM-INSURE"
E38. BusinessObject "Legal and Regulatory Landscape"
E39. BusinessObject "Market Conditions"
E40. BusinessObject "Product Performance"
E41. DataObject "Market Statistics"
E42. DataObject "Market Analysis"
E43. DataObject "Product Analysis"
E44. DataObject "Candidate Business Rule Set"
E45. DataObject "Candidate Product Configuration"
E46. DataObject "Enterprise Data Warehouse"

Hubungan:
R1. Aggregation dari E46 ke E45
R2. Aggregation dari E46 ke E44
R3. Aggregation dari E46 ke E43
R4. Aggregation dari E46 ke E42
R5. Aggregation dari E46 ke E41
R6. Realization dari E42 ke E39
R7. Realization dari E43 ke E40
R8. Access dengan accessType=Read dari E34 ke E46
R9. Access dengan accessType=Write dari E34 ke E42
R10. Access dengan accessType=Write dari E34 ke E43
R11. Realization dari E34 ke E31
R12. Serving dari E31 ke E19
R13. Access dengan accessType=Write dari E35 ke E44
R14. Access dengan accessType=Write dari E36 ke E45
R15. Access dengan accessType=Read dari E37 ke E46
R16. Aggregation dari E32 ke E37
R17. Aggregation dari E32 ke E36
R18. Aggregation dari E32 ke E35
R19. Realization dari E32 ke E29
R20. Serving dari E29 ke E21
R21. Access dengan accessType=Read dari E19 ke E33
R22. Access dengan accessType=Read dari E19 ke E40
R23. Access dengan accessType=Read dari E19 ke E39
R24. Access dengan accessType=Read dari E19 ke E38
R25. Access dengan accessType=Write dari E19 ke E28
R26. Triggering dari E19 ke E20
R27. Triggering dari E17 ke E18
R28. Triggering dari E18 ke E19
R29. Assignment dari E13 ke E18
R30. Triggering dari E26 ke E19
R31. Triggering dari E30 ke E19
R32. Triggering dari E20 ke E24
R33. Access dengan accessType=Read dari E20 ke E28
R34. Triggering dari E24 ke E19 "unfavorable assessment result"
R35. Triggering dari E24 ke E21 "favorable"
R36. Assignment dari E10 ke E19
R37. Aggregation dari E10 ke E7
R38. Aggregation dari E10 ke E9
R39. Aggregation dari E10 ke E16
R40. Assignment dari E10 ke E21
R41. Assignment dari E11 ke E20
R42. Aggregation dari E11 ke E1
R43. Aggregation dari E11 ke E2
R44. Aggregation dari E11 ke E3
R45. Aggregation dari E11 ke E4
R46. Aggregation dari E21 ke E14
R47. Access dengan accessType=Read dari E21 ke E28
R48. Access dengan accessType=Write dari E21 ke E27
R49. Triggering dari E21 ke E22
R50. Access dengan accessType=Read dari E22 ke E27
R51. Triggering dari E22 ke E25
R52. Assignment dari E12 ke E22
R53. Aggregation dari E12 ke E15
R54. Aggregation dari E12 ke E8
R55. Aggregation dari E12 ke E6
R56. Aggregation dari E12 ke E5
R57. Triggering dari E25 ke E23 "Go"
R58. Triggering dari E25 ke E19 "No-Go"
