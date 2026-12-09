Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 54 elemen dan 58 hubungan.
Judul: Organisational view

Elemen:
E1. Grouping "Organisational Governance content"
E2. Grouping "Organisational Functional content"
E3. BusinessCollaboration "Digital Public Service Delivery Model" (di dalam E2)
E4. BusinessProcess "Means for Public Policy Objectives Convergence Assurance and Control" (di dalam E1)
E5. Contract "Specific Agreement" (di dalam E1)
E6. Stakeholder "Business" (di dalam E3)
E7. Stakeholder "Organisation" (di dalam E3)
E8. Stakeholder "Public Administration" (di dalam E3)
E9. Stakeholder "Legal Entity" (di dalam E3)
E10. Stakeholder "Individual" (di dalam E3)
E11. Contract "Framework Agreement" (di dalam E1)
E12. BusinessRole "Agent" (di dalam E3)
E13. Contract "Organisational Interoperability Agreement" (di dalam E1)
E14. Contract "Organisational Agreement" (di dalam E1)
E15. Equipment "Digital Public Service Delivery Machine Agent" (di dalam E3)
E16. BusinessActor "Digital Public Service Delivery Human Agent" (di dalam E3)
E17. BusinessRole "Data Owner" (di dalam E1)
E18. BusinessRole "Digital Public Service Delivery Consumer" (di dalam E3)
E19. BusinessFunction "Digital Public Service Delivery" (di dalam E3)
E20. BusinessRole "Digital Public Service Delivery Provider" (di dalam E3)
E21. Container "Technical view - application"
E22. ValueStream "Delegation of Powers Provisioning Digital Public Services" (di dalam E1)
E23. ApplicationComponent "Interoperable Digital Solution" (di dalam E21)
E24. BusinessInterface "Digital Public Service Delivery" (di dalam E2)
E25. ApplicationInterface "Machine to Machine Interface" (di dalam E23)
E26. ApplicationInterface "Human Interface" (di dalam E23)
E27. Container "Legal view"
E28. ValueStream "Granularity of Legal Requirements" (di dalam E27)
E29. Constraint "Interoperable Digital Public Service Implementation Orientation" (di dalam E1)
E30. ApplicationService "Digital Solution Service" (di dalam E23)
E31. BusinessObject "Digital Public Service Catalogue" (di dalam E2)
E32. BusinessObject "Information Risk Management Component" (di dalam E1)
E33. BusinessObject "Shared Legal Framework" (di dalam E27)
E34. WorkPackage "Digitalisation Roadmap" (di dalam E1)
E35. BusinessService "Digital Public Service" (di dalam E2)
E36. CourseOfAction "Public Policy" (di dalam E27)
E37. BusinessObject "Digital Governance" (di dalam E1)
E38. Goal "Digital Agenda" (di dalam E1)
E39. BusinessObject "Shared Governance Framework"
E40. Capability "Digital Business Capability" (di dalam E2)
E41. BusinessObject "Information" (di dalam E2)
E42. AndJunction "Junction" (di dalam E41)
E43. BusinessObject "Security Governance" (di dalam E1)
E44. Principle "Architecture Principle"
E45. Requirement "Detail-Level Architecture Requirement"
E46. BusinessObject "Interoperability Framework" (di dalam E1)
E47. Goal "Interoperability Strategy" (di dalam E1)
E48. DataObject "Solution Specification"
E49. BusinessObject "Security Framework" (di dalam E1)
E50. Container "Semantic view"
E51. Representation "Representation" (di dalam E50)
E52. DataObject "Ontology" (di dalam E50)
E53. BusinessObject "Privacy Framework" (di dalam E1)
E54. Meaning "Knowledge" (di dalam E51)

Hubungan:
R1. Aggregation dari E41 ke E41
R2. Association dari E42 ke E51
R3. Association dari E42 ke E52
R4. Association dari E42 ke E40
R5. Access dengan accessType=Write dari E35 ke E41
R6. Realization dari E35 ke E40
R7. Realization dari E35 ke E36
R8. Aggregation dari E35 ke E35
R9. Serving dari E24 ke E3
R10. Assignment dari E24 ke E35
R11. Specialization dari E6 ke E7
R12. Specialization dari E7 ke E9
R13. Specialization dari E8 ke E7
R14. Specialization dari E10 ke E9
R15. Assignment dari E12 ke E9
R16. Serving dari E12 ke E18
R17. Serving dari E12 ke E20
R18. Serving dari E15 ke E12
R19. Serving dari E16 ke E12
R20. Assignment dari E18 ke E19
R21. Assignment dari E18 ke E9
R22. Assignment dari E20 ke E19
R23. Assignment dari E20 ke E8
R24. Association dari E31 ke E35
R25. Realization dari E23 ke E35
R26. Aggregation dari E23 ke E23
R27. Assignment dari E25 ke E30
R28. Realization dari E25 ke E24
R29. Assignment dari E26 ke E30
R30. Realization dari E26 ke E24
R31. Influence dari E33 ke E2
R32. Influence dari E33 ke E1
R33. Influence dari E28 ke E29
R34. Specialization dari E13 ke E14
R35. Association dari E14 ke E17 "signs or agrees upon"
R36. Composition dari E11 ke E14
R37. Specialization dari E5 ke E11
R38. Association dari E4 ke E5
R39. Association dari E37 ke E14
R40. Association dari E37 ke E49
R41. Association dari E37 ke E53
R42. Association dari E37 ke E46
R43. Specialization dari E37 ke E43
R44. Association dari E38 ke E37
R45. Influence dari E38 ke E47
R46. Association dari E47 ke E46
R47. Realization dari E34 ke E38
R48. Realization dari E34 ke E29
R49. Influence dari E22 ke E29
R50. Association dari E32 ke E37 "support"
R51. Aggregation dari E39 ke E1
R52. Aggregation dari E39 ke E2
R53. Influence dari E44 ke E45
R54. Influence dari E44 ke E2
R55. Influence dari E44 ke E1
R56. Association dari E45 ke E2 "Adds granularity"
R57. Association dari E45 ke E1 "Adds granularity"
R58. Realization dari E48 ke E45
