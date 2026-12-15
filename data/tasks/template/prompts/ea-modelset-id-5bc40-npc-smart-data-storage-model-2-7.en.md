Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 13 elements and 8 relationships.
Title: NPC Smart Data Storage Model 2.7

Elements:
E1. Container "NPC Structured Storage Conceptual Architecture"
E2. Container "NPC Named Domain Storage" (inside E1)
E3. Container "NPC Indexed Collections Storage" (inside E2)
E4. TechnologyInterface "NPC Level 4 Collectible Entities (Named Domains of Indexed Collections of Non-Fungible Entities)" (inside E3)
E5. TechnologyInterface "NPC Level 4 Collectible Entities (Named Domains of Non-Fungible Entities)" (inside E2)
E6. Container "NPC Key-Entity Storage" (inside E1)
E7. TechnologyInterface "NPC Level 2 Persistable Entities (Keyed Non-Fungible Entity Model)" (inside E6)
E8. TechnologyInterface "NPC Level 1 Managed Entity Model" (inside E1)
E9. TechnologyInterface "NPC Storage Keys" (inside E1)
E10. TechnologyInterface "NPC Level 0 Basic Entity Model" (inside E1)
E11. TechnologyInterface "NPC-KONG (Keyed Object Notation for Geeks)" (inside E1)
E12. Container "NEO Storage Model"
E13. TechnologyInterface "NEO Hashtable (Key-Value Pair) Storage Model" (inside E12)

Relationships:
R1. Serving from E13 to E7
R2. Serving from E13 to E5
R3. Serving from E5 to E4
R4. Serving from E9 to E5
R5. Serving from E8 to E5
R6. Serving from E8 to E7
R7. Serving from E11 to E9
R8. Serving from E10 to E8
