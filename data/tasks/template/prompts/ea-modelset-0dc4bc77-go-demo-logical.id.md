Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 4 elemen dan 4 hubungan.
Judul: go-demo-logical

Elemen:
E1. ApplicationService "load balancer"
E2. ApplicationService "proxy"
E3. ApplicationService "go-demo"
E4. ApplicationService "go-demo-db"

Hubungan:
R1. Flow dari E1 ke E2
R2. Flow dari E2 ke E1
R3. Flow dari E3 ke E4
R4. Flow dari E1 ke E3
