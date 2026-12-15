Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 5 elemen dan 4 hubungan.
Judul: Proceshiërarchie - specialisatie

Elemen:
E1. BusinessProcess "Behandelen vergunningaanvraag"
E2. BusinessProcess "Behandelen evenementen-vergunningaanvraag"
E3. BusinessProcess "Behandelen omgevings-vergunningaanvraag"
E4. BusinessProcess "Behandelen omgevings-vergunningaanvraag regulier"
E5. BusinessProcess "Behandelen omgevings-vergunningaanvraag uitgebreid"

Hubungan:
R1. Specialization dari E2 ke E1
R2. Specialization dari E3 ke E1
R3. Specialization dari E4 ke E3
R4. Specialization dari E5 ke E3
