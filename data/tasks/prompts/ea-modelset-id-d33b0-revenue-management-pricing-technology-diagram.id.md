Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 20 elemen dan 19 hubungan.
Judul: Revenue Management & Pricing Technology Diagram

Elemen:
E1. ApplicationService "Pricing Module for Group Reservation"
E2. ApplicationService "Group Sales Tool"
E3. ApplicationService "Group Reservation"
E4. ApplicationService "Group Offer Manager"
E5. ApplicationService "Availability Calculator (Realtime)"
E6. ApplicationService "Fare Engine"
E7. ApplicationService "Forecaster"
E8. ApplicationService "Market Observation Engine"
E9. ApplicationFunction "Linear Optimization Problem Solver"
E10. ApplicationFunction "Availability Request Processor (High Throughput directed)"
E11. ApplicationFunction "E-Commerce Web Portal"
E12. ApplicationFunction "Data Loader"
E13. ApplicationFunction "Integrator"
E14. ApplicationFunction "Store"
E15. ApplicationFunction "Analyzer"
E16. ApplicationFunction "Shop System"
E17. ApplicationComponent "Forecast"
E18. ApplicationComponent "Bookings/Direct Sales"
E19. ApplicationComponent "Availability Optimization"
E20. ApplicationComponent "Availability Management"

Hubungan:
R1. Aggregation dari E4 ke E2
R2. Aggregation dari E4 ke E3
R3. Aggregation dari E4 ke E1
R4. Assignment dari E17 ke E15
R5. Assignment dari E17 ke E14
R6. Assignment dari E17 ke E13
R7. Assignment dari E17 ke E12
R8. Assignment dari E19 ke E9
R9. Assignment dari E20 ke E10
R10. Realization dari E9 ke E5
R11. Assignment dari E18 ke E11
R12. Assignment dari E18 ke E16
R13. Realization dari E11 ke E4
R14. Serving dari E16 ke E11
R15. Realization dari E12 ke E7
R16. Realization dari E13 ke E7
R17. Realization dari E14 ke E7
R18. Realization dari E15 ke E7
R19. Realization dari E10 ke E5
