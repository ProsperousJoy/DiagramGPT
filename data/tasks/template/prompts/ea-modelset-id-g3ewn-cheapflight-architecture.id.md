Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 33 elemen dan 38 hubungan.
Judul: Cheapflight Architecture

Elemen:
E1. Grouping "Payment provider"
E2. Grouping "Cheapflight"
E3. BusinessRole "Passenger" (di dalam E2)
E4. BusinessService "Online check-in" (di dalam E2)
E5. BusinessService "Self check-in" (di dalam E2)
E6. BusinessService "Online booking" (di dalam E2)
E7. Representation "SMS" (di dalam E2)
E8. BusinessProcess "Departure Process" (di dalam E2)
E9. BusinessProcess "Baggage drop-off" (di dalam E8)
E10. BusinessProcess "Check-in process" (di dalam E8)
E11. BusinessProcess "Boarding" (di dalam E8)
E12. BusinessObject "Boarding pass" (di dalam E2)
E13. BusinessObject "Ticket" (di dalam E2)
E14. BusinessProcess "Booking process" (di dalam E2)
E15. Representation "PDF" (di dalam E2)
E16. BusinessRole "Customer Agent" (di dalam E2)
E17. ApplicationService "Seat reservation" (di dalam E2)
E18. ApplicationService "KIosk checkin" (di dalam E2)
E19. ApplicationService "Payment Verification Service" (di dalam E1)
E20. ApplicationService "Flight reservation" (di dalam E2)
E21. ApplicationInterface "Payment verification interface" (di dalam E1)
E22. Node "Kiosk Terminal" (di dalam E2)
E23. DataObject "e-Ticket" (di dalam E2)
E24. ApplicationComponent "Reservation system" (di dalam E2)
E25. ApplicationComponent "Kiosk system" (di dalam E22)
E26. ApplicationInterface "Get reservation data" (di dalam E2)
E27. ApplicationInterface "Access customer data" (di dalam E2)
E28. ApplicationComponent "CRM System" (di dalam E2)
E29. TechnologyService "Data storage" (di dalam E2)
E30. DataObject "Customer data" (di dalam E28)
E31. Node "Linux Server" (di dalam E2)
E32. SystemSoftware "DBMS" (di dalam E31)
E33. Artifact "Ticket information" (di dalam E2)

Hubungan:
R1. Realization dari E14 ke E6
R2. Serving dari E6 ke E3
R3. Serving dari E20 ke E14
R4. Serving dari E17 ke E10
R5. Realization dari E24 ke E17
R6. Realization dari E24 ke E20
R7. Realization dari E23 ke E13
R8. Access dengan accessType=Write dari E14 ke E13
R9. Access dengan accessType=Read dari E3 ke E13
R10. Access dengan accessType=ReadWrite dari E24 ke E23
R11. Realization dari E7 ke E13
R12. Realization dari E15 ke E13
R13. Assignment dari E31 ke E32
R14. Serving dari E29 ke E24
R15. Realization dari E32 ke E29
R16. Realization dari E33 ke E23
R17. Access dengan accessType=ReadWrite dari E32 ke E33
R18. Composition dari E8 ke E10
R19. Composition dari E8 ke E9
R20. Composition dari E8 ke E11
R21. Realization dari E25 ke E18
R22. Serving dari E18 ke E10
R23. Realization dari E10 ke E5
R24. Realization dari E10 ke E4
R25. Serving dari E5 ke E3
R26. Serving dari E4 ke E3
R27. Access dengan accessType=Read dari E10 ke E13
R28. Access dengan accessType=Write dari E10 ke E12
R29. Access dengan accessType=Read dari E3 ke E12
R30. Assignment dari E16 ke E9
R31. Realization dari E22 ke E25
R32. Association dari E24 ke E26
R33. Serving dari E26 ke E25
R34. Access dengan accessType=ReadWrite dari E28 ke E30
R35. Association dari E28 ke E27
R36. Serving dari E27 ke E24
R37. Serving dari E21 ke E24
R38. Serving dari E19 ke E20
