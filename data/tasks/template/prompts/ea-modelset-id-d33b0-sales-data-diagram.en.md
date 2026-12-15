Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 10 elements and 9 relationships.
Title: Sales Data Diagram

Elements:
E1. BusinessObject "Passenger"
E2. BusinessObject "Reservation"
E3. BusinessObject "Booking Class"
E4. BusinessObject "<<InformationObject>> Offering"
E5. BusinessObject "Service" (inside E4)
E6. BusinessObject "Ticket"
E7. BusinessObject "Booking"
E8. BusinessObject "Price"
E9. BusinessObject "Air/Ground Products" (inside E4)
E10. BusinessObject "Service Class"

Relationships:
R1. Aggregation from E9 to E5
R2. Aggregation from E8 to E4
R3. Aggregation from E3 to E8
R4. Aggregation from E10 to E8
R5. Aggregation from E1 to E2
R6. Aggregation from E1 to E7
R7. Association from E6 to E1 "<<1To1>> holds"
R8. Aggregation from E2 to E7
R9. Aggregation from E7 to E6
