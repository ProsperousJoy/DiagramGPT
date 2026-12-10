Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 11 elements and 9 relationships.
Title: Sales Technology Diagram

Elements:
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

Relationships:
R1. Assignment from E9 to E5
R2. Realization from E5 to E1
R3. Realization from E6 to E2
R4. Serving from E6 to E7
R5. Realization from E7 to E3
R6. Assignment from E11 to E6
R7. Assignment from E11 to E7
R8. Assignment from E10 to E8
R9. Realization from E8 to E4
