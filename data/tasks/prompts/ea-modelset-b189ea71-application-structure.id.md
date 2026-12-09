Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 5 elemen dan 3 hubungan.
Judul: Application Structure

Elemen:
E1. Grouping "DMS light"
E2. ApplicationComponent "Web Server" (di dalam E1)
E3. ApplicationComponent "Web Application" (di dalam E1)
E4. ApplicationComponent "OCR Scan Utility" (di dalam E1)
E5. ApplicationComponent "Database" (di dalam E1)

Hubungan:
R1. Triggering dari E3 ke E5 "SQL statements"
R2. Triggering dari E2 ke E3 "HTTP request"
R3. Triggering dari E4 ke E2 "document files and meta data"
