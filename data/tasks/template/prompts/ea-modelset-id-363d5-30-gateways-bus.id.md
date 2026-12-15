Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 13 elemen dan 9 hubungan.
Judul: 30-Gateways & Bus

Elemen:
E1. Label (tanpa label)
E2. Grouping "Exporters/Importers"
E3. TechnologyFunction "Projector" (di dalam E2)
E4. TechnologyFunction "QueryProcessor" (di dalam E2)
E5. Path "FederationGatewaySender"
E6. Path "HTTPGatewaySender"
E7. Path "MailerGatewaySender"
E8. TechnologyFunction "FederationGateway"
E9. TechnologyFunction "HTTPGateway"
E10. TechnologyFunction "MailerGateway"
E11. TechnologyFunction "FederationGatewayProcessor"
E12. TechnologyFunction "HTTPGatewayProcessor"
E13. TechnologyFunction "MailerGatewayProcessor"

Hubungan:
R1. Composition dari E8 ke E11 "[]"
R2. Composition dari E9 ke E12 "[]"
R3. Composition dari E10 ke E13 "[]"
R4. Flow dari E5 ke E8
R5. Flow dari E6 ke E9
R6. Flow dari E7 ke E10
R7. Flow dari E2 ke E5
R8. Flow dari E2 ke E6
R9. Flow dari E2 ke E7
