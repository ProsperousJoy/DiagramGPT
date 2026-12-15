Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 47 elemen dan 54 hubungan.
Judul: Default View

Elemen:
E1. BusinessProcess "Register"
E2. BusinessProcess "Complex Process with long Documentation"
E3. BusinessProcess "Deprecated Process"
E4. BusinessRole "Business Role 1" (di dalam E2)
E5. BusinessService "Customer Information Service" (di dalam E1)
E6. BusinessService "Hub Service" (di dalam E2)
E7. BusinessService "Information Retrieval" (di dalam E1)
E8. BusinessFunction "Business Function 7" (di dalam E2)
E9. BusinessFunction "Business Function 1" (di dalam E2)
E10. BusinessService "Hub 1" (di dalam E6)
E11. BusinessProcess "Business Process 7.1" (di dalam E8)
E12. BusinessFunction "Business Function 2" (di dalam E3)
E13. BusinessService "Data Service" (di dalam E8)
E14. BusinessFunction "Business Function 1.1" (di dalam E9)
E15. BusinessService "Hub 2" (di dalam E6)
E16. BusinessProcess "Business Process 7.2" (di dalam E8)
E17. BusinessService "Business Service 1" (di dalam E1)
E18. BusinessService "Hub 3" (di dalam E6)
E19. BusinessService "Business Service 2" (di dalam E3)
E20. BusinessFunction "Business Function 1.2" (di dalam E9)
E21. BusinessProcess "Business Process 7.3" (di dalam E8)
E22. BusinessObject "Object Hub" (di dalam E6)
E23. BusinessObject "Data" (di dalam E8)
E24. BusinessFunction "Business Function 3" (di dalam E3)
E25. BusinessFunction "Business Function 1.3" (di dalam E9)
E26. BusinessProcess "Business Process 7.4" (di dalam E8)
E27. BusinessFunction "Customer Registration controller" (di dalam E1)
E28. BusinessService "Hub Chatty Common Functionality" (di dalam E6)
E29. BusinessService "Customer Information" (di dalam E1)
E30. BusinessObject "Business Object 1" (di dalam E9)
E31. BusinessService "Information Validation" (di dalam E1)
E32. BusinessFunction "Business Function 3.1" (di dalam E24)
E33. BusinessFunction "Business Function 3.2" (di dalam E24)
E34. BusinessService "Business Service C5" (di dalam E2)
E35. BusinessService "Business Service C1" (di dalam E2)
E36. BusinessService "Business Service C2" (di dalam E2)
E37. BusinessService "Business Service C3" (di dalam E2)
E38. BusinessService "Business Service C4" (di dalam E2)
E39. DataObject "Data Object 1"
E40. ApplicationService "Simple Dead Service"
E41. ApplicationService "Application Service 1"
E42. ApplicationService "Application Service 2"
E43. ApplicationService "Application Service 3"
E44. SystemSoftware "DBMS"
E45. ApplicationComponent "Application Component 1"
E46. ApplicationComponent "Application Component 3"
E47. ApplicationComponent "Application Component 2"

Hubungan:
R1. Flow dari E1 ke E2
R2. Serving dari E5 ke E7
R3. Serving dari E7 ke E31
R4. Serving dari E31 ke E17
R5. Serving dari E17 ke E29
R6. Serving dari E17 ke E7
R7. Association dari E27 ke E5
R8. Association dari E27 ke E7
R9. Association dari E27 ke E31
R10. Serving dari E9 ke E6
R11. Triggering dari E14 ke E6
R12. Serving dari E14 ke E10
R13. Serving dari E14 ke E18
R14. Serving dari E20 ke E6
R15. Serving dari E20 ke E15
R16. Serving dari E25 ke E6
R17. Serving dari E25 ke E28
R18. Serving dari E4 ke E9
R19. Triggering dari E6 ke E8
R20. Triggering dari E10 ke E15
R21. Serving dari E15 ke E18
R22. Serving dari E15 ke E16
R23. Serving dari E15 ke E11
R24. Serving dari E18 ke E21
R25. Association dari E18 ke E16
R26. Access dengan accessType=Write dari E28 ke E22
R27. Serving dari E28 ke E26
R28. Serving dari E28 ke E21
R29. Association dari E28 ke E8
R30. Association dari E28 ke E36
R31. Association dari E28 ke E38
R32. Serving dari E28 ke E34
R33. Triggering dari E11 ke E16
R34. Association dari E11 ke E13
R35. Triggering dari E16 ke E21
R36. Serving dari E16 ke E13
R37. Triggering dari E21 ke E26
R38. Access dengan accessType=Write dari E13 ke E23
R39. Serving dari E35 ke E28
R40. Serving dari E37 ke E28
R41. Realization dari E12 ke E19
R42. Realization dari E44 ke E31
R43. Association dari E44 ke E17
R44. Association dari E44 ke E29
R45. Serving dari E41 ke E9
R46. Serving dari E42 ke E9
R47. Realization dari E45 ke E41
R48. Realization dari E45 ke E42
R49. Serving dari E43 ke E25
R50. Access dengan accessType=Write dari E43 ke E39
R51. Realization dari E39 ke E30
R52. Realization dari E47 ke E43
R53. Aggregation dari E46 ke E45
R54. Aggregation dari E46 ke E47
