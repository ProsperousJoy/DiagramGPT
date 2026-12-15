Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 22 elements and 21 relationships.
Title: Aviation Core Data Architecture

Elements:
E1. BusinessObject "<<InformationObject>> Point of Sale"
E2. BusinessObject "<<InformationObject>> Offering"
E3. BusinessObject "Customer"
E4. BusinessObject "Sales Channel" (inside E1)
E5. BusinessObject "Service" (inside E2)
E6. BusinessObject "Accounts" (inside E1)
E7. BusinessObject "Air/Ground Products" (inside E2)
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

Relationships:
R1. Association from E9 to E3 "<<1To1>> resolves to"
R2. Aggregation from E9 to E8
R3. Association from E12 to E9 "<<1To1>> holds"
R4. Association from E3 to E1 "services"
R5. Aggregation from E16 to E17
R6. Association from E16 to E21 "<<1To1>>assigned to"
R7. Aggregation from E16 to E12
R8. Association from E17 to E18 "services"
R9. Aggregation from E13 to E14 "extended by"
R10. Aggregation from E13 to E16
R11. Aggregation from E1 to E2 "sells"
R12. Aggregation from E6 to E4
R13. Aggregation from E7 to E5
R14. Association from E11 to E8
R15. Aggregation from E15 to E11 "carries"
R16. Association from E15 to E16 "<<1To1>>"
R17. Association from E20 to E15 "<<1To1>> current"
R18. Association from E22 to E20 "<<1To1>>"
R19. Association from E22 to E12 "<<1To1>>"
R20. Association from E19 to E15 "<<1To1>>"
R21. Aggregation from E10 to E1
