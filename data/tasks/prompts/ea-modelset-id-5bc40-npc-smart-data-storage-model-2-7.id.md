Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 13 elemen dan 8 hubungan.
Judul: NPC Smart Data Storage Model 2.7

Elemen:
E1. Container "NPC Structured Storage Conceptual Architecture"
E2. Container "NPC Named Domain Storage" (di dalam E1)
E3. Container "NPC Indexed Collections Storage" (di dalam E2)
E4. TechnologyInterface "NPC Level 4 Collectible Entities (Named Domains of Indexed Collections of Non-Fungible Entities)" (di dalam E3)
E5. TechnologyInterface "NPC Level 4 Collectible Entities (Named Domains of Non-Fungible Entities)" (di dalam E2)
E6. Container "NPC Key-Entity Storage" (di dalam E1)
E7. TechnologyInterface "NPC Level 2 Persistable Entities (Keyed Non-Fungible Entity Model)" (di dalam E6)
E8. TechnologyInterface "NPC Level 1 Managed Entity Model" (di dalam E1)
E9. TechnologyInterface "NPC Storage Keys" (di dalam E1)
E10. TechnologyInterface "NPC Level 0 Basic Entity Model" (di dalam E1)
E11. TechnologyInterface "NPC-KONG (Keyed Object Notation for Geeks)" (di dalam E1)
E12. Container "NEO Storage Model"
E13. TechnologyInterface "NEO Hashtable (Key-Value Pair) Storage Model" (di dalam E12)

Hubungan:
R1. Serving dari E13 ke E7
R2. Serving dari E13 ke E5
R3. Serving dari E5 ke E4
R4. Serving dari E9 ke E5
R5. Serving dari E8 ke E5
R6. Serving dari E8 ke E7
R7. Serving dari E11 ke E9
R8. Serving dari E10 ke E8
