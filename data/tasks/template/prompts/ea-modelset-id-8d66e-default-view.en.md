Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 47 elements and 54 relationships.
Title: Default View

Elements:
E1. BusinessProcess "Register"
E2. BusinessProcess "Complex Process with long Documentation"
E3. BusinessProcess "Deprecated Process"
E4. BusinessRole "Business Role 1" (inside E2)
E5. BusinessService "Customer Information Service" (inside E1)
E6. BusinessService "Hub Service" (inside E2)
E7. BusinessService "Information Retrieval" (inside E1)
E8. BusinessFunction "Business Function 7" (inside E2)
E9. BusinessFunction "Business Function 1" (inside E2)
E10. BusinessService "Hub 1" (inside E6)
E11. BusinessProcess "Business Process 7.1" (inside E8)
E12. BusinessFunction "Business Function 2" (inside E3)
E13. BusinessService "Data Service" (inside E8)
E14. BusinessFunction "Business Function 1.1" (inside E9)
E15. BusinessService "Hub 2" (inside E6)
E16. BusinessProcess "Business Process 7.2" (inside E8)
E17. BusinessService "Business Service 1" (inside E1)
E18. BusinessService "Hub 3" (inside E6)
E19. BusinessService "Business Service 2" (inside E3)
E20. BusinessFunction "Business Function 1.2" (inside E9)
E21. BusinessProcess "Business Process 7.3" (inside E8)
E22. BusinessObject "Object Hub" (inside E6)
E23. BusinessObject "Data" (inside E8)
E24. BusinessFunction "Business Function 3" (inside E3)
E25. BusinessFunction "Business Function 1.3" (inside E9)
E26. BusinessProcess "Business Process 7.4" (inside E8)
E27. BusinessFunction "Customer Registration controller" (inside E1)
E28. BusinessService "Hub Chatty Common Functionality" (inside E6)
E29. BusinessService "Customer Information" (inside E1)
E30. BusinessObject "Business Object 1" (inside E9)
E31. BusinessService "Information Validation" (inside E1)
E32. BusinessFunction "Business Function 3.1" (inside E24)
E33. BusinessFunction "Business Function 3.2" (inside E24)
E34. BusinessService "Business Service C5" (inside E2)
E35. BusinessService "Business Service C1" (inside E2)
E36. BusinessService "Business Service C2" (inside E2)
E37. BusinessService "Business Service C3" (inside E2)
E38. BusinessService "Business Service C4" (inside E2)
E39. DataObject "Data Object 1"
E40. ApplicationService "Simple Dead Service"
E41. ApplicationService "Application Service 1"
E42. ApplicationService "Application Service 2"
E43. ApplicationService "Application Service 3"
E44. SystemSoftware "DBMS"
E45. ApplicationComponent "Application Component 1"
E46. ApplicationComponent "Application Component 3"
E47. ApplicationComponent "Application Component 2"

Relationships:
R1. Flow from E1 to E2
R2. Serving from E5 to E7
R3. Serving from E7 to E31
R4. Serving from E31 to E17
R5. Serving from E17 to E29
R6. Serving from E17 to E7
R7. Association from E27 to E5
R8. Association from E27 to E7
R9. Association from E27 to E31
R10. Serving from E9 to E6
R11. Triggering from E14 to E6
R12. Serving from E14 to E10
R13. Serving from E14 to E18
R14. Serving from E20 to E6
R15. Serving from E20 to E15
R16. Serving from E25 to E6
R17. Serving from E25 to E28
R18. Serving from E4 to E9
R19. Triggering from E6 to E8
R20. Triggering from E10 to E15
R21. Serving from E15 to E18
R22. Serving from E15 to E16
R23. Serving from E15 to E11
R24. Serving from E18 to E21
R25. Association from E18 to E16
R26. Access with accessType=Write from E28 to E22
R27. Serving from E28 to E26
R28. Serving from E28 to E21
R29. Association from E28 to E8
R30. Association from E28 to E36
R31. Association from E28 to E38
R32. Serving from E28 to E34
R33. Triggering from E11 to E16
R34. Association from E11 to E13
R35. Triggering from E16 to E21
R36. Serving from E16 to E13
R37. Triggering from E21 to E26
R38. Access with accessType=Write from E13 to E23
R39. Serving from E35 to E28
R40. Serving from E37 to E28
R41. Realization from E12 to E19
R42. Realization from E44 to E31
R43. Association from E44 to E17
R44. Association from E44 to E29
R45. Serving from E41 to E9
R46. Serving from E42 to E9
R47. Realization from E45 to E41
R48. Realization from E45 to E42
R49. Serving from E43 to E25
R50. Access with accessType=Write from E43 to E39
R51. Realization from E39 to E30
R52. Realization from E47 to E43
R53. Aggregation from E46 to E45
R54. Aggregation from E46 to E47
