Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 11 elemen dan 9 hubungan.
Judul: Sales Technology Diagram

Elemen:
E1. ApplicationService "Sales Management System"
E2. ApplicationService "Booking System"
E3. ApplicationService "Direct Sales Platform"
E4. ApplicationService "Inventory Management System"
E5. ApplicationFunction "Customer Relationship Management System"
E6. ApplicationFunction "Shop System"
E7. ApplicationFunction "E-Commerce Web Portal"
E8. ApplicationFunction "Flight Scheduling System"
E9. ApplicationComponent "Sales"
E10. ApplicationComponent "Planning & Scheduling"
E11. ApplicationComponent "Bookings/Direct Sales"

Hubungan:
R1. Assignment dari E9 ke E5
R2. Realization dari E5 ke E1
R3. Realization dari E6 ke E2
R4. Serving dari E6 ke E7
R5. Realization dari E7 ke E3
R6. Assignment dari E11 ke E6
R7. Assignment dari E11 ke E7
R8. Assignment dari E10 ke E8
R9. Realization dari E8 ke E4
