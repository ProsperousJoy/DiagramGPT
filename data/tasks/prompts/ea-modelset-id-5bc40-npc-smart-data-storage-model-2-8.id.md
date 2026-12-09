Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 15 elemen dan 9 hubungan.
Judul: NPC Smart Data Storage Model 2.8

Elemen:
E1. Container "NPC Structured Storage Conceptual Architecture"
E2. Container "NPC Key-Entity Storage Model" (di dalam E1)
E3. Container "NPC Named Domain Storage Model" (di dalam E1)
E4. Container "NPC Named Parent Domain" (di dalam E3)
E5. Container "NPC Indexed Collections Storage Model" (di dalam E4)
E6. TechnologyInterface "NPC Level 3 Deletable Entities (Tombstoneable Keyed Non-Fungible Entity Model)" (di dalam E2)
E7. TechnologyInterface "NPC Level 4 Collectible Entities (Named Domains of Indexed Collections of Non-Fungible Entities)" (di dalam E5)
E8. TechnologyInterface "NPC Level 2 Persistable Entities (Keyed Non-Fungible Entity Model)" (di dalam E2)
E9. TechnologyInterface "NPC Level 4 Collectible Entities (Named Domains of Non-Fungible Entities)" (di dalam E4)
E10. TechnologyInterface "NPC Level 1 Managed Entity Model" (di dalam E1)
E11. TechnologyInterface "NPC Storage Keys" (di dalam E1)
E12. TechnologyInterface "NPC Level 0 Basic Entity Model" (di dalam E1)
E13. TechnologyInterface "NPC-KONG (Keyed Object Notation for Geeks)" (di dalam E1)
E14. Container "NEO Storage Model"
E15. TechnologyInterface "NEO Hashtable (Key-Value Pair) Storage Model" (di dalam E14)

Hubungan:
R1. Serving dari E15 ke E8
R2. Serving dari E15 ke E9
R3. Serving dari E8 ke E6
R4. Serving dari E9 ke E7
R5. Serving dari E11 ke E9
R6. Serving dari E10 ke E9
R7. Serving dari E10 ke E8
R8. Serving dari E13 ke E11
R9. Serving dari E12 ke E10
