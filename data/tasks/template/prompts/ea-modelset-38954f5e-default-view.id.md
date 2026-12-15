Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 6 hubungan.
Judul: Default View

Elemen:
E1. ApplicationInterface "WEB UI"
E2. ApplicationInterface "REST API"
E3. ApplicationService "Web Application Service"
E4. ApplicationService "REST Application Service"
E5. ApplicationFunction "REST Functions"
E6. ApplicationFunction "Delete Poitn of Interest" (di dalam E5)
E7. ApplicationFunction "Get Scored Houses" (di dalam E5)
E8. ApplicationComponent "Web Application"
E9. ApplicationComponent "REST Application"
E10. ApplicationFunction "Add Point of Interest" (di dalam E5)
E11. ApplicationFunction "Add Trip" (di dalam E5)
E12. ApplicationFunction "Get Point of Interest" (di dalam E5)

Hubungan:
R1. Assignment dari E2 ke E4
R2. Serving dari E2 ke E8
R3. Assignment dari E1 ke E3
R4. Realization dari E4 ke E5
R5. Realization dari E8 ke E3
R6. Realization dari E9 ke E4
