Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 46 elements and 58 relationships.
Title: ex3b

Elements:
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

Relationships:
R1. Aggregation from E46 to E45
R2. Aggregation from E46 to E44
R3. Aggregation from E46 to E43
R4. Aggregation from E46 to E42
R5. Aggregation from E46 to E41
R6. Realization from E42 to E39
R7. Realization from E43 to E40
R8. Access with accessType=Read from E34 to E46
R9. Access with accessType=Write from E34 to E42
R10. Access with accessType=Write from E34 to E43
R11. Realization from E34 to E31
R12. Serving from E31 to E19
R13. Access with accessType=Write from E35 to E44
R14. Access with accessType=Write from E36 to E45
R15. Access with accessType=Read from E37 to E46
R16. Aggregation from E32 to E37
R17. Aggregation from E32 to E36
R18. Aggregation from E32 to E35
R19. Realization from E32 to E29
R20. Serving from E29 to E21
R21. Access with accessType=Read from E19 to E33
R22. Access with accessType=Read from E19 to E40
R23. Access with accessType=Read from E19 to E39
R24. Access with accessType=Read from E19 to E38
R25. Access with accessType=Write from E19 to E28
R26. Triggering from E19 to E20
R27. Triggering from E17 to E18
R28. Triggering from E18 to E19
R29. Assignment from E13 to E18
R30. Triggering from E26 to E19
R31. Triggering from E30 to E19
R32. Triggering from E20 to E24
R33. Access with accessType=Read from E20 to E28
R34. Triggering from E24 to E19 "unfavorable assessment result"
R35. Triggering from E24 to E21 "favorable"
R36. Assignment from E10 to E19
R37. Aggregation from E10 to E7
R38. Aggregation from E10 to E9
R39. Aggregation from E10 to E16
R40. Assignment from E10 to E21
R41. Assignment from E11 to E20
R42. Aggregation from E11 to E1
R43. Aggregation from E11 to E2
R44. Aggregation from E11 to E3
R45. Aggregation from E11 to E4
R46. Aggregation from E21 to E14
R47. Access with accessType=Read from E21 to E28
R48. Access with accessType=Write from E21 to E27
R49. Triggering from E21 to E22
R50. Access with accessType=Read from E22 to E27
R51. Triggering from E22 to E25
R52. Assignment from E12 to E22
R53. Aggregation from E12 to E15
R54. Aggregation from E12 to E8
R55. Aggregation from E12 to E6
R56. Aggregation from E12 to E5
R57. Triggering from E25 to E23 "Go"
R58. Triggering from E25 to E19 "No-Go"
