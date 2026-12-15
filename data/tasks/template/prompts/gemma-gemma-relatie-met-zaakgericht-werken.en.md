Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 7 elements and 7 relationships.
Title: Relatie met zaakgericht werken

Elements:
E1. Value "Waarde"
E2. BusinessRole "Klant"
E3. BusinessService "Omgevingsvergunning"
E4. BusinessProcess "Behandelen aanvraag omgevingsvergunning"
E5. BusinessObject "Zaaktype "Behandelen aanvraag omgevingsvergunning""
E6. BusinessProcess "Behandelen aanvraag vergunning sloop pand Rozendreef 441"
E7. BusinessObject "Zaak 1234-ab-5678"

Relationships:
R1. Serving from E3 to E2
R2. Realization from E4 to E3
R3. Aggregation from E4 to E6
R4. Association from E1 to E3
R5. Aggregation from E5 to E7
R6. Association from E5 to E4
R7. Access with accessType=Access from E6 to E7
