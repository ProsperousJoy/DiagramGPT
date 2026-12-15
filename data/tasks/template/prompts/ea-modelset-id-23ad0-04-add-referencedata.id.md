Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 7 elemen dan 7 hubungan.
Judul: 04_add_referencedata

Elemen:
E1. BusinessService "Add Item"
E2. ApplicationComponent "datetime"
E3. ApplicationComponent "pandas"
E4. ApplicationComponent "sqlalchemy"
E5. ApplicationComponent "insert_referencedata.py"
E6. TechnologyFunction "fmg.find_dataset"
E7. Artifact "fmg.referencedata"

Hubungan:
R1. Triggering dari E5 ke E6
R2. Realization dari E5 ke E1
R3. Access dengan accessType=Write dari E5 ke E7
R4. Serving dari E2 ke E5
R5. Serving dari E3 ke E5
R6. Serving dari E4 ke E5
R7. Flow dari E6 ke E5
