Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 13 elements and 9 relationships.
Title: 30-Gateways & Bus

Elements:
E1. Label (no label)
E2. Grouping "Exporters/Importers"
E3. TechnologyFunction "Projector" (inside E2)
E4. TechnologyFunction "QueryProcessor" (inside E2)
E5. Path "FederationGatewaySender"
E6. Path "HTTPGatewaySender"
E7. Path "MailerGatewaySender"
E8. TechnologyFunction "FederationGateway"
E9. TechnologyFunction "HTTPGateway"
E10. TechnologyFunction "MailerGateway"
E11. TechnologyFunction "FederationGatewayProcessor"
E12. TechnologyFunction "HTTPGatewayProcessor"
E13. TechnologyFunction "MailerGatewayProcessor"

Relationships:
R1. Composition from E8 to E11 "[]"
R2. Composition from E9 to E12 "[]"
R3. Composition from E10 to E13 "[]"
R4. Flow from E5 to E8
R5. Flow from E6 to E9
R6. Flow from E7 to E10
R7. Flow from E2 to E5
R8. Flow from E2 to E6
R9. Flow from E2 to E7
