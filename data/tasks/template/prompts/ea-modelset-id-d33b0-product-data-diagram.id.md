Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 4 hubungan.
Judul: Product Data Diagram

Elemen:
E1. BusinessObject "<<InformationObject>> Product Management"
E2. BusinessObject "<<InformationObject>> Offering"
E3. Artifact "Systems Data"
E4. BusinessObject "Systems Data" (di dalam E1)
E5. BusinessObject "Service" (di dalam E2)
E6. BusinessObject "Product Requirements" (di dalam E1)
E7. Artifact "Product Data and Requirements"
E8. BusinessObject "Air/Ground Products" (di dalam E2)
E9. Label "not in the standard"

Hubungan:
R1. Aggregation dari E8 ke E5
R2. Association dari E1 ke E2
R3. Association dari E4 ke E3
R4. Association dari E6 ke E7
