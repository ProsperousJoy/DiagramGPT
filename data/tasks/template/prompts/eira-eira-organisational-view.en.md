Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 54 elements and 58 relationships.
Title: Organisational view

Elements:
E1. Grouping "Organisational Governance content"
E2. Grouping "Organisational Functional content"
E3. BusinessCollaboration "Digital Public Service Delivery Model" (inside E2)
E4. BusinessProcess "Means for Public Policy Objectives Convergence Assurance and Control" (inside E1)
E5. Contract "Specific Agreement" (inside E1)
E6. Stakeholder "Business" (inside E3)
E7. Stakeholder "Organisation" (inside E3)
E8. Stakeholder "Public Administration" (inside E3)
E9. Stakeholder "Legal Entity" (inside E3)
E10. Stakeholder "Individual" (inside E3)
E11. Contract "Framework Agreement" (inside E1)
E12. BusinessRole "Agent" (inside E3)
E13. Contract "Organisational Interoperability Agreement" (inside E1)
E14. Contract "Organisational Agreement" (inside E1)
E15. Equipment "Digital Public Service Delivery Machine Agent" (inside E3)
E16. BusinessActor "Digital Public Service Delivery Human Agent" (inside E3)
E17. BusinessRole "Data Owner" (inside E1)
E18. BusinessRole "Digital Public Service Delivery Consumer" (inside E3)
E19. BusinessFunction "Digital Public Service Delivery" (inside E3)
E20. BusinessRole "Digital Public Service Delivery Provider" (inside E3)
E21. Container "Technical view - application"
E22. ValueStream "Delegation of Powers Provisioning Digital Public Services" (inside E1)
E23. ApplicationComponent "Interoperable Digital Solution" (inside E21)
E24. BusinessInterface "Digital Public Service Delivery" (inside E2)
E25. ApplicationInterface "Machine to Machine Interface" (inside E23)
E26. ApplicationInterface "Human Interface" (inside E23)
E27. Container "Legal view"
E28. ValueStream "Granularity of Legal Requirements" (inside E27)
E29. Constraint "Interoperable Digital Public Service Implementation Orientation" (inside E1)
E30. ApplicationService "Digital Solution Service" (inside E23)
E31. BusinessObject "Digital Public Service Catalogue" (inside E2)
E32. BusinessObject "Information Risk Management Component" (inside E1)
E33. BusinessObject "Shared Legal Framework" (inside E27)
E34. WorkPackage "Digitalisation Roadmap" (inside E1)
E35. BusinessService "Digital Public Service" (inside E2)
E36. CourseOfAction "Public Policy" (inside E27)
E37. BusinessObject "Digital Governance" (inside E1)
E38. Goal "Digital Agenda" (inside E1)
E39. BusinessObject "Shared Governance Framework"
E40. Capability "Digital Business Capability" (inside E2)
E41. BusinessObject "Information" (inside E2)
E42. AndJunction "Junction" (inside E41)
E43. BusinessObject "Security Governance" (inside E1)
E44. Principle "Architecture Principle"
E45. Requirement "Detail-Level Architecture Requirement"
E46. BusinessObject "Interoperability Framework" (inside E1)
E47. Goal "Interoperability Strategy" (inside E1)
E48. DataObject "Solution Specification"
E49. BusinessObject "Security Framework" (inside E1)
E50. Container "Semantic view"
E51. Representation "Representation" (inside E50)
E52. DataObject "Ontology" (inside E50)
E53. BusinessObject "Privacy Framework" (inside E1)
E54. Meaning "Knowledge" (inside E51)

Relationships:
R1. Aggregation from E41 to E41
R2. Association from E42 to E51
R3. Association from E42 to E52
R4. Association from E42 to E40
R5. Access with accessType=Write from E35 to E41
R6. Realization from E35 to E40
R7. Realization from E35 to E36
R8. Aggregation from E35 to E35
R9. Serving from E24 to E3
R10. Assignment from E24 to E35
R11. Specialization from E6 to E7
R12. Specialization from E7 to E9
R13. Specialization from E8 to E7
R14. Specialization from E10 to E9
R15. Assignment from E12 to E9
R16. Serving from E12 to E18
R17. Serving from E12 to E20
R18. Serving from E15 to E12
R19. Serving from E16 to E12
R20. Assignment from E18 to E19
R21. Assignment from E18 to E9
R22. Assignment from E20 to E19
R23. Assignment from E20 to E8
R24. Association from E31 to E35
R25. Realization from E23 to E35
R26. Aggregation from E23 to E23
R27. Assignment from E25 to E30
R28. Realization from E25 to E24
R29. Assignment from E26 to E30
R30. Realization from E26 to E24
R31. Influence from E33 to E2
R32. Influence from E33 to E1
R33. Influence from E28 to E29
R34. Specialization from E13 to E14
R35. Association from E14 to E17 "signs or agrees upon"
R36. Composition from E11 to E14
R37. Specialization from E5 to E11
R38. Association from E4 to E5
R39. Association from E37 to E14
R40. Association from E37 to E49
R41. Association from E37 to E53
R42. Association from E37 to E46
R43. Specialization from E37 to E43
R44. Association from E38 to E37
R45. Influence from E38 to E47
R46. Association from E47 to E46
R47. Realization from E34 to E38
R48. Realization from E34 to E29
R49. Influence from E22 to E29
R50. Association from E32 to E37 "support"
R51. Aggregation from E39 to E1
R52. Aggregation from E39 to E2
R53. Influence from E44 to E45
R54. Influence from E44 to E2
R55. Influence from E44 to E1
R56. Association from E45 to E2 "Adds granularity"
R57. Association from E45 to E1 "Adds granularity"
R58. Realization from E48 to E45
