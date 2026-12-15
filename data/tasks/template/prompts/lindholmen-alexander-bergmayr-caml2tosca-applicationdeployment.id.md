Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 5 elemen dan 4 hubungan.
Judul: ApplicationDeployment

Elemen:
E1. InstanceSpecification "PHPApplication"
E2. InstanceSpecification "ApachePHPModule"
E3. InstanceSpecification "ApacheWebServer"
E4. Slot (tanpa label) (di dalam E3)
E5. InstanceSpecification "Ubuntu-13_10-Server"

Hubungan:
R1. Dependency dari E1 ke E2
R2. Deployment dari E3 ke E1
R3. Deployment dari E3 ke E2
R4. Deployment dari E5 ke E3
