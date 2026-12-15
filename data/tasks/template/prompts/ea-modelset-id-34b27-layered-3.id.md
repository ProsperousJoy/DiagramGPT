Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 8 elemen dan 3 hubungan.
Judul: Layered

Elemen:
E1. BusinessActor "Not me"
E2. BusinessService "Infrastructural support: Zoo-net"
E3. ApplicationService "Intrusion Detection"
E4. ApplicationService "Remote access"
E5. ApplicationService "Proxy"
E6. ApplicationComponent "Squid Proxy"
E7. ApplicationComponent "VPN"
E8. ApplicationComponent "SSH"

Hubungan:
R1. Realization dari E7 ke E4
R2. Realization dari E8 ke E4
R3. Realization dari E6 ke E4
