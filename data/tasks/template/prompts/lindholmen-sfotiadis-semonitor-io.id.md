Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 6 elemen dan 4 hubungan.
Judul: IO

Elemen:
E1. Class "RHParser"
E2. Operation "getReleaseHistory" (di dalam E1)
E3. Class "ReportGenerator"
E4. Operation "saveReport" (di dalam E3)
E5. Class "ReleaseHistory"
E6. Class "Presenter"

Hubungan:
R1. Dependency dari E1 ke E5
R2. Dependency dari E3 ke E5
R3. Dependency dari E6 ke E3
R4. Dependency dari E6 ke E1
