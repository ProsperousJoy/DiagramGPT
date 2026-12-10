Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 5 elements and 4 relationships.
Title: Proceshiërarchie - specialisatie

Elements:
E1. BusinessProcess "Behandelen vergunningaanvraag"
E2. BusinessProcess "Behandelen evenementen-vergunningaanvraag"
E3. BusinessProcess "Behandelen omgevings-vergunningaanvraag"
E4. BusinessProcess "Behandelen omgevings-vergunningaanvraag regulier"
E5. BusinessProcess "Behandelen omgevings-vergunningaanvraag uitgebreid"

Relationships:
R1. Specialization from E2 to E1
R2. Specialization from E3 to E1
R3. Specialization from E4 to E3
R4. Specialization from E5 to E3
