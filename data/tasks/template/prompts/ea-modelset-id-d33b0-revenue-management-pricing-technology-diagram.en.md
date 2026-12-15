Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 20 elements and 19 relationships.
Title: Revenue Management & Pricing Technology Diagram

Elements:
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

Relationships:
R1. Aggregation from E4 to E2
R2. Aggregation from E4 to E3
R3. Aggregation from E4 to E1
R4. Assignment from E17 to E15
R5. Assignment from E17 to E14
R6. Assignment from E17 to E13
R7. Assignment from E17 to E12
R8. Assignment from E19 to E9
R9. Assignment from E20 to E10
R10. Realization from E9 to E5
R11. Assignment from E18 to E11
R12. Assignment from E18 to E16
R13. Realization from E11 to E4
R14. Serving from E16 to E11
R15. Realization from E12 to E7
R16. Realization from E13 to E7
R17. Realization from E14 to E7
R18. Realization from E15 to E7
R19. Realization from E10 to E5
