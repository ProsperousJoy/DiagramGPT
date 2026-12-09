Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 8 elemen dan 9 hubungan.
Judul: CD Workshop

Elemen:
E1. Node "Ubuntu"
E2. ApplicationComponent "books-ui (AngularJS, Bootstrap, NodeJS)" (di dalam E1)
E3. ApplicationService "nginx" (di dalam E1)
E4. ApplicationComponent "Microservice 02" (di dalam E1)
E5. ApplicationComponent "Microservice 01" (di dalam E1)
E6. ApplicationComponent "books-service (Scala, Spray, MongoDB)" (di dalam E1)
E7. ApplicationComponent "Microservice 03" (di dalam E1)
E8. DataObject "FS" (di dalam E1)

Hubungan:
R1. Association dari E3 ke E2
R2. Association dari E3 ke E6
R3. Association dari E3 ke E5
R4. Association dari E3 ke E4
R5. Association dari E3 ke E7
R6. Access dengan accessType=Write dari E6 ke E8
R7. Access dengan accessType=Write dari E5 ke E8
R8. Access dengan accessType=Write dari E4 ke E8
R9. Access dengan accessType=Write dari E7 ke E8
