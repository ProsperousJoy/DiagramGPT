Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 13 hubungan.
Judul: Flight Ops Data Diagram

Elemen:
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

Hubungan:
R1. Aggregation dari E9 ke E11 "assigned to"
R2. Aggregation dari E9 ke E5 "contains ground activities at"
R3. Aggregation dari E3 ke E2 "reported on in"
R4. Aggregation dari E2 ke E4 "reported on in"
R5. Aggregation dari E2 ke E1 "consists of"
R6. Aggregation dari E4 ke E7
R7. Aggregation dari E7 ke E6 "consists of"
R8. Aggregation dari E8 ke E4 "home base of"
R9. Aggregation dari E8 ke E9 "home base of"
R10. Association dari E10 ke E11 "<<1To1>>assigned to"
R11. Aggregation dari E13 ke E10
R12. Association dari E13 ke E14 "<<1To1>> Flight Plan is part of"
R13. Association dari E13 ke E12 "<<1To1>> is considered in calculation of"
