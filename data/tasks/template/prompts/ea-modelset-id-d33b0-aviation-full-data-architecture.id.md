Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 45 elemen dan 50 hubungan.
Judul: Aviation Full Data Architecture

Elemen:
E1. BusinessObject "Report Entry"
E2. BusinessObject "Loyalty Data"
E3. BusinessObject "Marketing Campaigns"
E4. BusinessObject "Booking Class"
E5. BusinessObject "<<InformationObject>> Point of Sale"
E6. BusinessObject "<<InformationObject>> Offering"
E7. BusinessObject "Customer"
E8. BusinessObject "Debrief Report"
E9. BusinessObject "Travel Documents"
E10. BusinessObject "Sales Channel" (di dalam E5)
E11. BusinessObject "Service" (di dalam E6)
E12. BusinessObject "Price"
E13. BusinessObject "Load Document"
E14. BusinessObject "Accounts" (di dalam E5)
E15. BusinessObject "Air/Ground Products" (di dalam E6)
E16. BusinessObject "Baggage"
E17. BusinessObject "Passenger"
E18. BusinessObject "Reservation"
E19. BusinessObject "Service Class"
E20. BusinessObject "Market"
E21. BusinessObject "Unit Load Device"
E22. BusinessObject "Cargo/Mail"
E23. BusinessObject "<<InformationObject>> Product Management"
E24. BusinessObject "Freight"
E25. BusinessObject "Ticket"
E26. BusinessObject "Booking"
E27. BusinessObject "Network"
E28. BusinessObject "Codeshare"
E29. BusinessObject "Systems Data" (di dalam E23)
E30. BusinessObject "Freight Document"
E31. BusinessObject "Product Requirements" (di dalam E23)
E32. BusinessObject "Aircraft"
E33. BusinessObject "Flight"
E34. BusinessObject "Flight Leg"
E35. BusinessObject "Airport"
E36. BusinessObject "Fleet"
E37. BusinessObject "Seat Map"
E38. BusinessObject "Flight Plan"
E39. BusinessObject "Crew Rotation"
E40. BusinessObject "Seat"
E41. BusinessObject "Load Sheet"
E42. BusinessObject "Aircraft Rotation"
E43. BusinessObject "Briefing Package"
E44. BusinessObject "Crew Member"
E45. BusinessObject "Station"

Hubungan:
R1. Association dari E17 ke E7 "<<1To1>> resolves to"
R2. Aggregation dari E17 ke E16
R3. Aggregation dari E17 ke E18
R4. Aggregation dari E17 ke E26
R5. Aggregation dari E17 ke E9
R6. Association dari E25 ke E17 "<<1To1>> holds"
R7. Association dari E7 ke E5 "services"
R8. Aggregation dari E7 ke E2
R9. Aggregation dari E7 ke E1 "reported on in"
R10. Aggregation dari E33 ke E34
R11. Association dari E33 ke E39 "<<1To1>>assigned to"
R12. Aggregation dari E33 ke E25
R13. Aggregation dari E33 ke E21
R14. Association dari E34 ke E35 "services"
R15. Aggregation dari E27 ke E28 "extended by"
R16. Aggregation dari E27 ke E33
R17. Aggregation dari E5 ke E6 "sells"
R18. Aggregation dari E14 ke E10
R19. Aggregation dari E15 ke E11
R20. Association dari E24 ke E16
R21. Aggregation dari E32 ke E24 "carries"
R22. Association dari E32 ke E33 "<<1To1>>"
R23. Aggregation dari E32 ke E42
R24. Association dari E37 ke E32 "<<1To1>> current"
R25. Association dari E40 ke E37 "<<1To1>>"
R26. Association dari E40 ke E25 "<<1To1>>"
R27. Association dari E36 ke E32 "<<1To1>>"
R28. Aggregation dari E20 ke E5
R29. Association dari E23 ke E6
R30. Aggregation dari E12 ke E6
R31. Aggregation dari E12 ke E25
R32. Aggregation dari E4 ke E12
R33. Aggregation dari E19 ke E12
R34. Aggregation dari E38 ke E33
R35. Association dari E38 ke E41 "<<1To1>> is considered in calculation of"
R36. Association dari E38 ke E43 "<<1To1>> Flight Plan is part of"
R37. Aggregation dari E18 ke E26
R38. Aggregation dari E26 ke E25
R39. Aggregation dari E21 ke E24
R40. Association dari E30 ke E24
R41. Association dari E22 ke E24
R42. Aggregation dari E13 ke E22
R43. Association dari E3 ke E7
R44. Aggregation dari E44 ke E39 "assigned to"
R45. Aggregation dari E44 ke E35 "contains ground activities at"
R46. Aggregation dari E42 ke E34 "consists of"
R47. Aggregation dari E45 ke E32 "home base of"
R48. Aggregation dari E45 ke E44 "home base of"
R49. Aggregation dari E1 ke E32 "reported on in"
R50. Aggregation dari E1 ke E8 "consists of"
