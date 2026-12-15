Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 20 elements and 15 relationships.
Title: Revenue Management & Pricing Application Diagram

Elements:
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

Relationships:
R1. Serving from E13 to E8
R2. Serving from E13 to E4
R3. Serving from E13 to E1
R4. Aggregation from E13 to E18
R5. Aggregation from E13 to E19
R6. Aggregation from E13 to E20
R7. Serving from E14 to E9
R8. Serving from E14 to E5
R9. Serving from E14 to E2
R10. Serving from E15 to E12
R11. Serving from E15 to E6
R12. Serving from E17 to E11
R13. Serving from E17 to E7
R14. Serving from E17 to E3
R15. Serving from E16 to E10
