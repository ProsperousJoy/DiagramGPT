Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 8 elements and 3 relationships.
Title: Layered

Elements:
E1. BusinessActor "Not me"
E2. BusinessService "Infrastructural support: Zoo-net"
E3. ApplicationService "Intrusion Detection"
E4. ApplicationService "Remote access"
E5. ApplicationService "Proxy"
E6. ApplicationComponent "Squid Proxy"
E7. ApplicationComponent "VPN"
E8. ApplicationComponent "SSH"

Relationships:
R1. Realization from E7 to E4
R2. Realization from E8 to E4
R3. Realization from E6 to E4
