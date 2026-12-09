Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 8 elemen dan 9 hubungan.
Judul: Configuration

Elemen:
E1. DataObject "(sub)domain"
E2. Label "Configuration per stage/site"
E3. DataObject "URL-pattern (regex from URL)"
E4. DataObject "Configuration"
E5. DataObject "URI-pattern (regex from subject-URI)"
E6. DataObject "Accept format"
E7. Label "GUI representation might differ from machine readable formats, but should contain the same information"
E8. DataObject "Data profile (actual data)"

Hubungan:
R1. Aggregation dari E4 ke E3
R2. Aggregation dari E4 ke E5
R3. Aggregation dari E4 ke E8
R4. Association dari E4 ke E6
R5. Association dari E4 ke E1
R6. Line dari E2 ke E1
R7. Line dari E2 ke E4
R8. Line dari E7 ke E6
R9. Line dari E7 ke E4
