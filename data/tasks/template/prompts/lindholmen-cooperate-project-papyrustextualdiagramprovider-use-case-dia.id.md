Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 6 elemen dan 5 hubungan.
Judul: Use Case Diagram

Elemen:
E1. Actor "Person"
E2. Actor "GPS Satellite System"
E3. Component "Navigationapp"
E4. UseCase "Destination Input" (di dalam E3)
E5. UseCase "Go To Destination" (di dalam E3)
E6. UseCase "Get Actuall Position" (di dalam E3)

Hubungan:
R1. Include dari E5 ke E4
R2. Include dari E5 ke E6
R3. Association dari E4 ke E1
R4. Association dari E5 ke E1
R5. Association dari E6 ke E2
