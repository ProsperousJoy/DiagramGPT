Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 4 elemen dan 4 hubungan.
Judul: Rollen TA-Eventorientatie

Elemen:
E1. DataObject "Event"
E2. ApplicationComponent "Producer"
E3. ApplicationComponent "Intermediairy"
E4. ApplicationComponent "Consumer"

Hubungan:
R1. Flow dari E2 ke E3
R2. Flow dari E3 ke E4
R3. Association dari R2 ke E1
R4. Association dari E1 ke R1
