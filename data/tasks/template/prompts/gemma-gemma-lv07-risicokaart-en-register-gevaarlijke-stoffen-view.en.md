Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 5 elements and 4 relationships.
Title: LV07 Risicokaart en -register gevaarlijke stoffen view

Elements:
E1. BusinessService "Inzicht in risicobronnen"
E2. BusinessService "Risico-informatie over eigen woonomgeving"
E3. ApplicationComponent "Risicoregister gevaarlijke stoffen"
E4. ApplicationComponent "Risicokaart.nl"
E5. ApplicationService "Bijhouding risico's gevaarlijke stoffen"

Relationships:
R1. Realization from E3 to E5
R2. Realization from E3 to E1
R3. Flow from E3 to E4
R4. Realization from E4 to E2
