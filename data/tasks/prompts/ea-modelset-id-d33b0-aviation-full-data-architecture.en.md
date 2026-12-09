Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 45 elements and 50 relationships.
Title: Aviation Full Data Architecture

Elements:
E1. BusinessObject "Report Entry"
E2. BusinessObject "Loyalty Data"
E3. BusinessObject "Marketing Campaigns"
E4. BusinessObject "Booking Class"
E5. BusinessObject "<<InformationObject>> Point of Sale"
E6. BusinessObject "<<InformationObject>> Offering"
E7. BusinessObject "Customer"
E8. BusinessObject "Debrief Report"
E9. BusinessObject "Travel Documents"
E10. BusinessObject "Sales Channel" (inside E5)
E11. BusinessObject "Service" (inside E6)
E12. BusinessObject "Price"
E13. BusinessObject "Load Document"
E14. BusinessObject "Accounts" (inside E5)
E15. BusinessObject "Air/Ground Products" (inside E6)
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
E29. BusinessObject "Systems Data" (inside E23)
E30. BusinessObject "Freight Document"
E31. BusinessObject "Product Requirements" (inside E23)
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

Relationships:
R1. Association from E17 to E7 "<<1To1>> resolves to"
R2. Aggregation from E17 to E16
R3. Aggregation from E17 to E18
R4. Aggregation from E17 to E26
R5. Aggregation from E17 to E9
R6. Association from E25 to E17 "<<1To1>> holds"
R7. Association from E7 to E5 "services"
R8. Aggregation from E7 to E2
R9. Aggregation from E7 to E1 "reported on in"
R10. Aggregation from E33 to E34
R11. Association from E33 to E39 "<<1To1>>assigned to"
R12. Aggregation from E33 to E25
R13. Aggregation from E33 to E21
R14. Association from E34 to E35 "services"
R15. Aggregation from E27 to E28 "extended by"
R16. Aggregation from E27 to E33
R17. Aggregation from E5 to E6 "sells"
R18. Aggregation from E14 to E10
R19. Aggregation from E15 to E11
R20. Association from E24 to E16
R21. Aggregation from E32 to E24 "carries"
R22. Association from E32 to E33 "<<1To1>>"
R23. Aggregation from E32 to E42
R24. Association from E37 to E32 "<<1To1>> current"
R25. Association from E40 to E37 "<<1To1>>"
R26. Association from E40 to E25 "<<1To1>>"
R27. Association from E36 to E32 "<<1To1>>"
R28. Aggregation from E20 to E5
R29. Association from E23 to E6
R30. Aggregation from E12 to E6
R31. Aggregation from E12 to E25
R32. Aggregation from E4 to E12
R33. Aggregation from E19 to E12
R34. Aggregation from E38 to E33
R35. Association from E38 to E41 "<<1To1>> is considered in calculation of"
R36. Association from E38 to E43 "<<1To1>> Flight Plan is part of"
R37. Aggregation from E18 to E26
R38. Aggregation from E26 to E25
R39. Aggregation from E21 to E24
R40. Association from E30 to E24
R41. Association from E22 to E24
R42. Aggregation from E13 to E22
R43. Association from E3 to E7
R44. Aggregation from E44 to E39 "assigned to"
R45. Aggregation from E44 to E35 "contains ground activities at"
R46. Aggregation from E42 to E34 "consists of"
R47. Aggregation from E45 to E32 "home base of"
R48. Aggregation from E45 to E44 "home base of"
R49. Aggregation from E1 to E32 "reported on in"
R50. Aggregation from E1 to E8 "consists of"
