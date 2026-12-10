Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 20 elemen dan 15 hubungan.
Judul: Revenue Management & Pricing Application Diagram

Elemen:
E1. BusinessService "Search Flights MultiPAX"
E2. BusinessService "Product & Service Availability"
E3. BusinessService "Fare Quote"
E4. BusinessService "Check Seat Availability MultiPAX"
E5. BusinessService "Manage Availability"
E6. BusinessService "Calculate Forecast"
E7. BusinessService "Manage & Distribute Fares"
E8. BusinessService "Search Flight Up 9 PAX"
E9. BusinessService "Manage Influences"
E10. BusinessService "Monitor Competitor Prices"
E11. BusinessService "Calculate Prices"
E12. BusinessService "Optimize Availability"
E13. ApplicationService "Group Offer Manager"
E14. ApplicationService "Availability Calculator (Realtime)"
E15. ApplicationService "Forecaster"
E16. ApplicationService "Market Observation Engine"
E17. ApplicationService "Fare Engine"
E18. ApplicationService "Group Sales Tool"
E19. ApplicationService "Group Reservation"
E20. ApplicationService "Pricing Module for Group Reservation"

Hubungan:
R1. Serving dari E13 ke E8
R2. Serving dari E13 ke E4
R3. Serving dari E13 ke E1
R4. Aggregation dari E13 ke E18
R5. Aggregation dari E13 ke E19
R6. Aggregation dari E13 ke E20
R7. Serving dari E14 ke E9
R8. Serving dari E14 ke E5
R9. Serving dari E14 ke E2
R10. Serving dari E15 ke E12
R11. Serving dari E15 ke E6
R12. Serving dari E17 ke E11
R13. Serving dari E17 ke E7
R14. Serving dari E17 ke E3
R15. Serving dari E16 ke E10
