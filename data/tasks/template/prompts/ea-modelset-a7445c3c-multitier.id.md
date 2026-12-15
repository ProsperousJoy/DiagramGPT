Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 6 elemen dan 2 hubungan.
Judul: multitier

Elemen:
E1. ApplicationCollaboration "Asiakas"
E2. Device "Päätelaite" (di dalam E1)
E3. ApplicationCollaboration "Logiikka"
E4. Node "Sovelluspalvelin" (di dalam E3)
E5. ApplicationCollaboration "Tieto"
E6. Artifact "Tietovarasto" (di dalam E5)

Hubungan:
R1. Serving dari E2 ke E4
R2. Access dengan accessType=Write dari E4 ke E6
