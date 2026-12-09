Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 22 elemen dan 21 hubungan.
Judul: Aviation Core Data Architecture

Elemen:
E1. BusinessObject "<<InformationObject>> Point of Sale"
E2. BusinessObject "<<InformationObject>> Offering"
E3. BusinessObject "Customer"
E4. BusinessObject "Sales Channel" (di dalam E1)
E5. BusinessObject "Service" (di dalam E2)
E6. BusinessObject "Accounts" (di dalam E1)
E7. BusinessObject "Air/Ground Products" (di dalam E2)
E8. BusinessObject "Baggage"
E9. BusinessObject "Passenger"
E10. BusinessObject "Market"
E11. BusinessObject "Freight"
E12. BusinessObject "Ticket"
E13. BusinessObject "Network"
E14. BusinessObject "Codeshare"
E15. BusinessObject "Aircraft"
E16. BusinessObject "Flight"
E17. BusinessObject "Flight Leg"
E18. BusinessObject "Airport"
E19. BusinessObject "Fleet"
E20. BusinessObject "Seat Map"
E21. BusinessObject "Crew Rotation"
E22. BusinessObject "Seat"

Hubungan:
R1. Association dari E9 ke E3 "<<1To1>> resolves to"
R2. Aggregation dari E9 ke E8
R3. Association dari E12 ke E9 "<<1To1>> holds"
R4. Association dari E3 ke E1 "services"
R5. Aggregation dari E16 ke E17
R6. Association dari E16 ke E21 "<<1To1>>assigned to"
R7. Aggregation dari E16 ke E12
R8. Association dari E17 ke E18 "services"
R9. Aggregation dari E13 ke E14 "extended by"
R10. Aggregation dari E13 ke E16
R11. Aggregation dari E1 ke E2 "sells"
R12. Aggregation dari E6 ke E4
R13. Aggregation dari E7 ke E5
R14. Association dari E11 ke E8
R15. Aggregation dari E15 ke E11 "carries"
R16. Association dari E15 ke E16 "<<1To1>>"
R17. Association dari E20 ke E15 "<<1To1>> current"
R18. Association dari E22 ke E20 "<<1To1>>"
R19. Association dari E22 ke E12 "<<1To1>>"
R20. Association dari E19 ke E15 "<<1To1>>"
R21. Aggregation dari E10 ke E1
