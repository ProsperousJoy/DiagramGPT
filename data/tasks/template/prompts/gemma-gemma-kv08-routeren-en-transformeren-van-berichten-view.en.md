Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 8 relationships.
Title: KV08 Routeren en transformeren van berichten view

Elements:
E1. ApplicationService "Transformeren van berichten"
E2. ApplicationService "Routeren van berichten"
E3. ApplicationService "Orkestreren van berichten"
E4. ApplicationService "Ontvangen van berichten"
E5. ApplicationService "Monitoren van berichtenverkeer"
E6. ApplicationService "Loggen van berichtenverkeer"
E7. ApplicationService "Beveiligen van berichtenverkeer"
E8. ApplicationService "Routeren en transformeren van berichten"
E9. ApplicationComponent "Gemeentelijke servicebuscomponent"

Relationships:
R1. Aggregation from E8 to E6
R2. Aggregation from E8 to E2
R3. Aggregation from E8 to E7
R4. Aggregation from E8 to E1
R5. Aggregation from E8 to E3
R6. Aggregation from E8 to E4
R7. Aggregation from E8 to E5
R8. Realization from E9 to E8
