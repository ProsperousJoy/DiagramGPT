Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 7 hubungan.
Judul: Value Stream Essense Sample

Elemen:
E1. ValueStream "Take a Trip"
E2. ValueStream "Plan a Trip" (di dalam E1)
E3. ValueStream "Ticket Trip" (di dalam E1)
E4. ValueStream "Prepare for Departure" (di dalam E1)
E5. ValueStream "Depart" (di dalam E1)
E6. ValueStream "Arrive at Destination" (di dalam E1)
E7. ValueStream "Terminate Trip" (di dalam E1)
E8. Stakeholder "Triggering Stakeholder(s)"
E9. CourseOfAction "Arrival at Final Destination"

Hubungan:
R1. Realization dari E1 ke E9
R2. Triggering dari E6 ke E7
R3. Triggering dari E5 ke E6
R4. Triggering dari E2 ke E3
R5. Triggering dari E4 ke E5
R6. Triggering dari E3 ke E4
R7. Association dengan isDirected=true dari E8 ke E1
