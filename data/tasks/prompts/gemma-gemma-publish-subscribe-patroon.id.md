Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 4 elemen dan 4 hubungan.
Judul: Publish–subscribe patroon

Elemen:
E1. DataObject "Subscription"
E2. ApplicationComponent "Publisher"
E3. ApplicationComponent "Intermediairy"
E4. ApplicationComponent "Subscriber"

Hubungan:
R1. Association dari E4 ke E1
R2. Flow dari E2 ke E3
R3. Flow dari E3 ke E4
R4. Access dengan accessType=Read dari E3 ke E1
