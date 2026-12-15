Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 13 relationships.
Title: Flight Ops Data Diagram

Elements:
E1. BusinessObject "Debrief Report"
E2. BusinessObject "Report Entry"
E3. BusinessObject "Customer"
E4. BusinessObject "Aircraft"
E5. BusinessObject "Airport"
E6. BusinessObject "Flight Leg"
E7. BusinessObject "Aircraft Rotation"
E8. BusinessObject "Station"
E9. BusinessObject "Crew Member"
E10. BusinessObject "Flight"
E11. BusinessObject "Crew Rotation"
E12. BusinessObject "Load Sheet"
E13. BusinessObject "Flight Plan"
E14. BusinessObject "Briefing Package"

Relationships:
R1. Aggregation from E9 to E11 "assigned to"
R2. Aggregation from E9 to E5 "contains ground activities at"
R3. Aggregation from E3 to E2 "reported on in"
R4. Aggregation from E2 to E4 "reported on in"
R5. Aggregation from E2 to E1 "consists of"
R6. Aggregation from E4 to E7
R7. Aggregation from E7 to E6 "consists of"
R8. Aggregation from E8 to E4 "home base of"
R9. Aggregation from E8 to E9 "home base of"
R10. Association from E10 to E11 "<<1To1>>assigned to"
R11. Aggregation from E13 to E10
R12. Association from E13 to E14 "<<1To1>> Flight Plan is part of"
R13. Association from E13 to E12 "<<1To1>> is considered in calculation of"
