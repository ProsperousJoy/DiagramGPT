Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 4 relationships.
Title: Rekreační létání

Elements:
E1. Grouping "Rekreační využití bezpilotních systémů"
E2. Node "Palubní řídící jednotka" (inside E1)
E3. Node "Pozemní řídící jednotka" (inside E1)
E4. Path "Přenos řídících povelů" (inside E1)
E5. TechnologyFunction "Příjem povelů pilota" (inside E2)
E6. TechnologyFunction "Vysílání povelů pilota" (inside E3)
E7. TechnologyFunction "Zpracování řídících povelů" (inside E2)
E8. TechnologyFunction "Stabilizace letadla" (inside E2)
E9. SystemSoftware "Firmware pozemní řídící jednotky" (inside E3)
E10. SystemSoftware "Firmware palubní řídící jednotky" (inside E2)
E11. Device "Bezpilotní letadlo" (inside E1)
E12. Device "Pozemní řídící stanice" (inside E1)

Relationships:
R1. Assignment from E4 to E6
R2. Assignment from E4 to E5
R3. Aggregation from E12 to E3
R4. Aggregation from E11 to E2
