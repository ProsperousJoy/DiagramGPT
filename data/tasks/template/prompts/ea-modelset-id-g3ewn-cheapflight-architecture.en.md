Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 33 elements and 38 relationships.
Title: Cheapflight Architecture

Elements:
E1. Grouping "Payment provider"
E2. Grouping "Cheapflight"
E3. BusinessRole "Passenger" (inside E2)
E4. BusinessService "Online check-in" (inside E2)
E5. BusinessService "Self check-in" (inside E2)
E6. BusinessService "Online booking" (inside E2)
E7. Representation "SMS" (inside E2)
E8. BusinessProcess "Departure Process" (inside E2)
E9. BusinessProcess "Baggage drop-off" (inside E8)
E10. BusinessProcess "Check-in process" (inside E8)
E11. BusinessProcess "Boarding" (inside E8)
E12. BusinessObject "Boarding pass" (inside E2)
E13. BusinessObject "Ticket" (inside E2)
E14. BusinessProcess "Booking process" (inside E2)
E15. Representation "PDF" (inside E2)
E16. BusinessRole "Customer Agent" (inside E2)
E17. ApplicationService "Seat reservation" (inside E2)
E18. ApplicationService "KIosk checkin" (inside E2)
E19. ApplicationService "Payment Verification Service" (inside E1)
E20. ApplicationService "Flight reservation" (inside E2)
E21. ApplicationInterface "Payment verification interface" (inside E1)
E22. Node "Kiosk Terminal" (inside E2)
E23. DataObject "e-Ticket" (inside E2)
E24. ApplicationComponent "Reservation system" (inside E2)
E25. ApplicationComponent "Kiosk system" (inside E22)
E26. ApplicationInterface "Get reservation data" (inside E2)
E27. ApplicationInterface "Access customer data" (inside E2)
E28. ApplicationComponent "CRM System" (inside E2)
E29. TechnologyService "Data storage" (inside E2)
E30. DataObject "Customer data" (inside E28)
E31. Node "Linux Server" (inside E2)
E32. SystemSoftware "DBMS" (inside E31)
E33. Artifact "Ticket information" (inside E2)

Relationships:
R1. Realization from E14 to E6
R2. Serving from E6 to E3
R3. Serving from E20 to E14
R4. Serving from E17 to E10
R5. Realization from E24 to E17
R6. Realization from E24 to E20
R7. Realization from E23 to E13
R8. Access with accessType=Write from E14 to E13
R9. Access with accessType=Read from E3 to E13
R10. Access with accessType=ReadWrite from E24 to E23
R11. Realization from E7 to E13
R12. Realization from E15 to E13
R13. Assignment from E31 to E32
R14. Serving from E29 to E24
R15. Realization from E32 to E29
R16. Realization from E33 to E23
R17. Access with accessType=ReadWrite from E32 to E33
R18. Composition from E8 to E10
R19. Composition from E8 to E9
R20. Composition from E8 to E11
R21. Realization from E25 to E18
R22. Serving from E18 to E10
R23. Realization from E10 to E5
R24. Realization from E10 to E4
R25. Serving from E5 to E3
R26. Serving from E4 to E3
R27. Access with accessType=Read from E10 to E13
R28. Access with accessType=Write from E10 to E12
R29. Access with accessType=Read from E3 to E12
R30. Assignment from E16 to E9
R31. Realization from E22 to E25
R32. Association from E24 to E26
R33. Serving from E26 to E25
R34. Access with accessType=ReadWrite from E28 to E30
R35. Association from E28 to E27
R36. Serving from E27 to E24
R37. Serving from E21 to E24
R38. Serving from E19 to E20
