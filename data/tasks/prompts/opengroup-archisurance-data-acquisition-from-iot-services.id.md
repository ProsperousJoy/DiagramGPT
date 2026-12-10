Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 10 elemen dan 8 hubungan.
Judul: Data Acquisition from IoT services

Elemen:
E1. Location "Home & Away Headquarters"
E2. Node "Data Acquisition Gateway" (di dalam E1)
E3. Location "External"
E4. Equipment "IoT Device" (di dalam E3)
E5. Equipment "Car Black Box" (di dalam E3)
E6. Equipment "Fitness Tracker" (di dalam E3)
E7. Equipment "Home Alarm System" (di dalam E3)
E8. Equipment "Smart Thermostat" (di dalam E3)
E9. Facility "Smart Home" (di dalam E3)
E10. DistributionNetwork "Energy Network" (di dalam E3)

Hubungan:
R1. Flow dari E4 ke E2
R2. Association dari E10 ke E8
R3. Aggregation dari E9 ke E8
R4. Aggregation dari E9 ke E7
R5. Specialization dari E8 ke E4
R6. Specialization dari E7 ke E4
R7. Specialization dari E6 ke E4
R8. Specialization dari E5 ke E4
