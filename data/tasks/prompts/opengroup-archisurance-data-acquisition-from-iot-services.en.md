Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 10 elements and 8 relationships.
Title: Data Acquisition from IoT services

Elements:
E1. Location "Home & Away Headquarters"
E2. Node "Data Acquisition Gateway" (inside E1)
E3. Location "External"
E4. Equipment "IoT Device" (inside E3)
E5. Equipment "Car Black Box" (inside E3)
E6. Equipment "Fitness Tracker" (inside E3)
E7. Equipment "Home Alarm System" (inside E3)
E8. Equipment "Smart Thermostat" (inside E3)
E9. Facility "Smart Home" (inside E3)
E10. DistributionNetwork "Energy Network" (inside E3)

Relationships:
R1. Flow from E4 to E2
R2. Association from E10 to E8
R3. Aggregation from E9 to E8
R4. Aggregation from E9 to E7
R5. Specialization from E8 to E4
R6. Specialization from E7 to E4
R7. Specialization from E6 to E4
R8. Specialization from E5 to E4
