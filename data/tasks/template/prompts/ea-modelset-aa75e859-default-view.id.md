Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 11 elemen dan 11 hubungan.
Judul: Default View

Elemen:
E1. ApplicationComponent "Container Shop"
E2. ApplicationComponent "ERP FI"
E3. ApplicationComponent "ERP MM"
E4. ApplicationComponent "Container DB"
E5. ApplicationComponent "Docker Plattform"
E6. ApplicationComponent "ERP"
E7. SystemSoftware "Operating System"
E8. SystemSoftware "Operating System"
E9. Device "HW A"
E10. Device "HW B"
E11. Node "Rack"

Hubungan:
R1. Serving dari E10 ke E8
R2. Serving dari E9 ke E7
R3. Serving dari E11 ke E9
R4. Serving dari E11 ke E10
R5. Serving dari E5 ke E1
R6. Serving dari E5 ke E4
R7. Serving dari E7 ke E5
R8. Serving dari E4 ke E1
R9. Serving dari E8 ke E6
R10. Serving dari E6 ke E3
R11. Serving dari E6 ke E2
