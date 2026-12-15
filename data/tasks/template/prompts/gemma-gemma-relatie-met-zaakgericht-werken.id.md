Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 7 elemen dan 7 hubungan.
Judul: Relatie met zaakgericht werken

Elemen:
E1. Value "Waarde"
E2. BusinessRole "Klant"
E3. BusinessService "Omgevingsvergunning"
E4. BusinessProcess "Behandelen aanvraag omgevingsvergunning"
E5. BusinessObject "Zaaktype "Behandelen aanvraag omgevingsvergunning""
E6. BusinessProcess "Behandelen aanvraag vergunning sloop pand Rozendreef 441"
E7. BusinessObject "Zaak 1234-ab-5678"

Hubungan:
R1. Serving dari E3 ke E2
R2. Realization dari E4 ke E3
R3. Aggregation dari E4 ke E6
R4. Association dari E1 ke E3
R5. Aggregation dari E5 ke E7
R6. Association dari E5 ke E4
R7. Access dengan accessType=Access dari E6 ke E7
