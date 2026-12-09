Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 8 hubungan.
Judul: 08. ArchiMate generic example

Elemen:
E1. WorkPackage "Business Transformation Project"
E2. BusinessService "Business service"
E3. Goal "Business Goal"
E4. BusinessProcess "Business process"
E5. WorkPackage "IT Development Project"
E6. ApplicationService "Application service"
E7. Goal "IT Goal"
E8. ApplicationComponent "Application component"
E9. Device "Server"

Hubungan:
R1. Realization dari E1 ke E2 "Realizes"
R2. Realization dari E9 ke E8 "Realizes"
R3. Realization dari E4 ke E2 "Realizes"
R4. Serving dari E6 ke E4 "Serves"
R5. Realization dari E6 ke E7 "Realizes"
R6. Realization dari E2 ke E3 "Realizes"
R7. Realization dari E5 ke E6 "Realizes"
R8. Realization dari E8 ke E6 "Realizes"
