Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 10 elemen dan 7 hubungan.
Judul: Default View

Elemen:
E1. Container "Server"
E2. Container "Docker" (di dalam E1)
E3. ApplicationComponent "Docker Image: OpenClinica/tomcat 1" (di dalam E2)
E4. ApplicationComponent "OpenClinica Database Instance 1" (di dalam E2)
E5. ApplicationComponent "Docker Image: postgres 1" (di dalam E2)
E6. ApplicationService "OpenClinica Service" (di dalam E1)
E7. ApplicationComponent "Docker Image: nginx - Proxy" (di dalam E2)
E8. ApplicationComponent "Docker Image: OpenClinica/tomcat 2" (di dalam E2)
E9. ApplicationComponent "OpenClinica Database Instance 2" (di dalam E2)
E10. ApplicationComponent "Docker Image: postgres 2" (di dalam E2)

Hubungan:
R1. Realization dari E7 ke E6
R2. Composition dari E4 ke E3
R3. Composition dari E4 ke E5
R4. Serving dari E4 ke E7
R5. Composition dari E9 ke E8
R6. Composition dari E9 ke E10
R7. Serving dari E9 ke E7
