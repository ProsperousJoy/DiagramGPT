Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 40 elemen dan 28 hubungan.
Judul: Business and Application Interface

Elemen:
E1. BusinessProcess "Pickup Car"
E2. BusinessService "Online Booking"
E3. BusinessService "Car Return"
E4. BusinessProcess "Booking Process"
E5. Node "Server"
E6. ApplicationComponent "MDM" (di dalam E5)
E7. BusinessRole "Dealer"
E8. BusinessActor "Best Car"
E9. SystemSoftware "DBMS2" (di dalam E5)
E10. SystemSoftware "DBMS1" (di dalam E5)
E11. BusinessService "Payment"
E12. ApplicationService "Manage Booking data"
E13. BusinessObject "Car Reservation"
E14. ApplicationService "Billing Service"
E15. BusinessRole "Customer"
E16. DataObject "Car Reservation Data"
E17. BusinessFunction "Contract Management"
E18. BusinessFunction "Car Rental"
E19. BusinessInterface "App"
E20. BusinessInterface "Web page"
E21. BusinessService "Book Car"
E22. BusinessService "Change Car"
E23. Artifact "Car Reservation Records"
E24. ApplicationInterface "Interface"
E25. BusinessProcess "Car Rental"
E26. BusinessProcess "Contact Management"
E27. ApplicationComponent "App"
E28. ApplicationInterface "API for reserations"
E29. BusinessProcess "Change Customer and Contract Data" (di dalam E26)
E30. BusinessProcess "Return car" (di dalam E18)
E31. BusinessProcess "Register new customer" (di dalam E17)
E32. BusinessProcess "Reserve car" (di dalam E18)
E33. ApplicationService "Reservation Service"
E34. ApplicationComponent "ERP" (di dalam E5)
E35. ApplicationComponent "CRM"
E36. ApplicationFunction "Finance" (di dalam E34)
E37. ApplicationFunction "Fleet Management" (di dalam E34)
E38. ApplicationFunction "Reservation" (di dalam E34)
E39. ApplicationComponent "Reservation System"
E40. ApplicationComponent "Fleet Management"

Hubungan:
R1. Realization dari E4 ke E2
R2. Serving dari E20 ke E15
R3. Serving dari E2 ke E20
R4. Realization dari E24 ke E20
R5. Realization dari E27 ke E24
R6. Serving dari E2 ke E19
R7. Serving dari E19 ke E15
R8. Realization dari E24 ke E19
R9. Realization dari E5 ke E40
R10. Realization dari E9 ke E6
R11. Realization dari E5 ke E6
R12. Realization dari E10 ke E40
R13. Realization dari E32 ke E21
R14. Realization dari E32 ke E22
R15. Realization dari E30 ke E3
R16. Serving dari E11 ke E15
R17. Realization dari E39 ke E12
R18. Realization dari E39 ke E14
R19. Composition dari E39 ke E28
R20. Serving dari E28 ke E27
R21. Realization dari E39 ke E33
R22. Serving dari E33 ke E27
R23. Serving dari E21 ke E20
R24. Serving dari E22 ke E19
R25. Serving dari E21 ke E19
R26. Serving dari E22 ke E20
R27. Realization dari E23 ke E16
R28. Realization dari E16 ke E13
