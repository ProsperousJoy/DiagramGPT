Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 3 hubungan.
Judul: Data Station

Elemen:
E1. Product "Data Station"
E2. ApplicationComponent "Data Station" (di dalam E1)
E3. ApplicationComponent "Train Yard" (di dalam E2)
E4. ApplicationComponent "FAIR Data Search Engine" (di dalam E2)
E5. ApplicationComponent "Train Validator" (di dalam E3)
E6. ApplicationComponent "Train Platform" (di dalam E3)
E7. ApplicationComponent "Gateway Metadata Index" (di dalam E4)
E8. ApplicationInterface "Findability Interface" (di dalam E2)
E9. DataObject "Data Station Metadata" (di dalam E2)

Hubungan:
R1. Flow dari E5 ke E6
R2. Serving dari E4 ke E8
R3. Access dengan accessType=Write dari E8 ke E9
