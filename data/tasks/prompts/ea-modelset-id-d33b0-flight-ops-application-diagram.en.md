Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 24 elements and 17 relationships.
Title: Flight Ops Application Diagram

Elements:
E1. BusinessService "Calculate Flight Plan"
E2. BusinessService "Distribute Operational Flight Plan"
E3. BusinessService "Manage Flight Plan"
E4. BusinessService "Provide Crew Briefing"
E5. BusinessService "Handle Flight Irregularities"
E6. BusinessService "Prepare Flight"
E7. BusinessService "Provide Payload And Fuel"
E8. BusinessService "Manage Crew Resources"
E9. BusinessService "Report Flight And Incidents"
E10. BusinessService "Flight Dispatch Management"
E11. BusinessService "Provide Navigation And Flight Information"
E12. BusinessService "Communication With Crew"
E13. BusinessService "Sign Load Sheet"
E14. BusinessService "Optimize Fuel"
E15. ApplicationService "Operations Control System"
E16. ApplicationService "Crew Management System"
E17. ApplicationService "Flight Planning Tool"
E18. ApplicationService "Flight Deck Support System"
E19. BusinessService "Provide Onboard Communication"
E20. BusinessService "Support Passenger Onboard"
E21. BusinessService "Slots Management"
E22. ApplicationService "Onboard Communication System"
E23. ApplicationService "Cabin Crew Support System"
E24. ApplicationService "Slot Manager"

Relationships:
R1. Serving from E17 to E11
R2. Serving from E17 to E7
R3. Serving from E17 to E4
R4. Serving from E17 to E2
R5. Serving from E17 to E1
R6. Serving from E18 to E13
R7. Serving from E18 to E9
R8. Serving from E18 to E6
R9. Serving from E15 to E10
R10. Serving from E15 to E5
R11. Serving from E15 to E3
R12. Serving from E15 to E14
R13. Serving from E24 to E21
R14. Serving from E16 to E12
R15. Serving from E16 to E8
R16. Serving from E22 to E19
R17. Serving from E23 to E20
