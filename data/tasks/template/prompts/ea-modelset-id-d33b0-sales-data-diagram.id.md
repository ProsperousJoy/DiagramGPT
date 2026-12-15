Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 10 elemen dan 9 hubungan.
Judul: Sales Data Diagram

Elemen:
E1. BusinessObject "Passenger"
E2. BusinessObject "Reservation"
E3. BusinessObject "Booking Class"
E4. BusinessObject "<<InformationObject>> Offering"
E5. BusinessObject "Service" (di dalam E4)
E6. BusinessObject "Ticket"
E7. BusinessObject "Booking"
E8. BusinessObject "Price"
E9. BusinessObject "Air/Ground Products" (di dalam E4)
E10. BusinessObject "Service Class"

Hubungan:
R1. Aggregation dari E9 ke E5
R2. Aggregation dari E8 ke E4
R3. Aggregation dari E3 ke E8
R4. Aggregation dari E10 ke E8
R5. Aggregation dari E1 ke E2
R6. Aggregation dari E1 ke E7
R7. Association dari E6 ke E1 "<<1To1>> holds"
R8. Aggregation dari E2 ke E7
R9. Aggregation dari E7 ke E6
