Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 66 elemen dan 23 hubungan.
Judul: Everything

Elemen:
E1. Label "This file contains an example of all elements."
E2. Container "Some Group"
E3. BusinessProcess "Business Process"
E4. BusinessActor "Business Actor"
E5. BusinessRole "Business Role"
E6. BusinessCollaboration "Business Collaboration"
E7. BusinessInterface "Business Interface"
E8. Contract "Contract"
E9. BusinessFunction "Business Function"
E10. BusinessProcess "Business Process"
E11. OrJunction "Or Junction"
E12. BusinessEvent "Business Event hello red fish blue fish"
E13. AndJunction "And Junction"
E14. AndJunction "Junction"
E15. BusinessEvent "Business Event"
E16. BusinessInteraction "Business Interaction"
E17. BusinessInterface "Business Interface"
E18. Product "Product"
E19. BusinessService "Business Service"
E20. BusinessProcess "Business Process"
E21. BusinessProcess "Business Process"
E22. Representation "Representation of us and all of that"
E23. BusinessObject "Business Object"
E24. BusinessService "Business Service"
E25. Location "Location"
E26. Grouping "Grouping"
E27. Meaning "Meaning"
E28. BusinessActor "Business Actor"
E29. Value "Value of some thing" (di dalam E26)
E30. Label "Referenced By Everything"
E31. ApplicationEvent "Application Event"
E32. ApplicationService "Application Service"
E33. DataObject "Data Object"
E34. ApplicationComponent "Application Component"
E35. ApplicationInterface "Application Interface"
E36. ApplicationInteraction "Application Interaction"
E37. ApplicationProcess "Application Process"
E38. ApplicationCollaboration "Application Collaboration"
E39. ApplicationFunction "Application Function"
E40. ApplicationComponent "Application Component"
E41. ApplicationInterface "Application Interface"
E42. ApplicationService "Application Service"
E43. Artifact "Artifact that I found one day"
E44. TechnologyFunction "Infrastructure Function"
E45. TechnologyService "Infrastructure Service"
E46. Path "Communication Path"
E47. TechnologyInterface "Infrastructure Interface"
E48. CommunicationNetwork "Network"
E49. TechnologyInterface "Infrastructure Interface"
E50. TechnologyService "Infrastructure Service"
E51. Device "Device"
E52. SystemSoftware "System Software"
E53. Node "Node"
E54. Node "Node"
E55. Device "Device"
E56. Stakeholder "Stakeholder"
E57. Driver "Driver"
E58. Assessment "Assessment"
E59. Goal "Goal"
E60. Principle "Principle"
E61. Requirement "Requirement"
E62. Constraint "Constraint"
E63. WorkPackage "Work Package"
E64. Deliverable "Deliverable"
E65. Plateau "Plateau"
E66. Gap "Gap"

Hubungan:
R1. Assignment dari E4 ke E5
R2. Realization dari E9 ke E19
R3. Access dengan accessType=Write dari E9 ke E8
R4. Flow dari E10 ke E14
R5. Flow dari E10 ke E11
R6. Triggering dari E15 ke E16
R7. Flow dari E16 ke E38
R8. Composition dari E25 ke R22
R9. Serving dari E34 ke E32
R10. Association dari E46 ke E48
R11. Influence dari E58 ke E59
R12. Aggregation dari E17 ke E7
R13. Composition dari E24 ke E19
R14. Specialization dari E54 ke E53
R15. Association dari E28 ke R17
R16. Flow dari E14 ke E20
R17. Flow dari E14 ke E21
R18. Flow dari E3 ke E13
R19. Triggering dari E13 ke E12
R20. Flow dari E11 ke E3
R21. Flow dari E11 ke E21
R22. Flow dari E21 ke E13
R23. Aggregation dari E26 ke R22
