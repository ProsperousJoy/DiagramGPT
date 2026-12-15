Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 40 elements and 28 relationships.
Title: Business and Application Interface

Elements:
E1. BusinessProcess "Pickup Car"
E2. BusinessService "Online Booking"
E3. BusinessService "Car Return"
E4. BusinessProcess "Booking Process"
E5. Node "Server"
E6. ApplicationComponent "MDM" (inside E5)
E7. BusinessRole "Dealer"
E8. BusinessActor "Best Car"
E9. SystemSoftware "DBMS2" (inside E5)
E10. SystemSoftware "DBMS1" (inside E5)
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
E29. BusinessProcess "Change Customer and Contract Data" (inside E26)
E30. BusinessProcess "Return car" (inside E18)
E31. BusinessProcess "Register new customer" (inside E17)
E32. BusinessProcess "Reserve car" (inside E18)
E33. ApplicationService "Reservation Service"
E34. ApplicationComponent "ERP" (inside E5)
E35. ApplicationComponent "CRM"
E36. ApplicationFunction "Finance" (inside E34)
E37. ApplicationFunction "Fleet Management" (inside E34)
E38. ApplicationFunction "Reservation" (inside E34)
E39. ApplicationComponent "Reservation System"
E40. ApplicationComponent "Fleet Management"

Relationships:
R1. Realization from E4 to E2
R2. Serving from E20 to E15
R3. Serving from E2 to E20
R4. Realization from E24 to E20
R5. Realization from E27 to E24
R6. Serving from E2 to E19
R7. Serving from E19 to E15
R8. Realization from E24 to E19
R9. Realization from E5 to E40
R10. Realization from E9 to E6
R11. Realization from E5 to E6
R12. Realization from E10 to E40
R13. Realization from E32 to E21
R14. Realization from E32 to E22
R15. Realization from E30 to E3
R16. Serving from E11 to E15
R17. Realization from E39 to E12
R18. Realization from E39 to E14
R19. Composition from E39 to E28
R20. Serving from E28 to E27
R21. Realization from E39 to E33
R22. Serving from E33 to E27
R23. Serving from E21 to E20
R24. Serving from E22 to E19
R25. Serving from E21 to E19
R26. Serving from E22 to E20
R27. Realization from E23 to E16
R28. Realization from E16 to E13
