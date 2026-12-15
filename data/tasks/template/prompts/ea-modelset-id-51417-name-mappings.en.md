Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 12 relationships.
Title: Name mappings

Elements:
E1. Representation "Ampersand script 1"
E2. DataObject "Schema-1"
E3. ApplicationComponent "API-1"
E4. ApplicationFunction "Name mapping"
E5. ApplicationComponent "Dataset"
E6. Representation "Ampersand script 2"
E7. Representation "INCLUDES stmt" (inside E6)
E8. DataObject "Schema-2"
E9. ApplicationComponent "API-2"

Relationships:
R1. Association with isDirected=true from E5 to E2 "satisfies"
R2. Association with isDirected=true from E5 to E8 "satisfies"
R3. Association with isDirected=true from E4 to E2 "maps-from"
R4. Association with isDirected=true from E4 to E8 "maps-to"
R5. Association with isDirected=true from E4 to E6 "source code"
R6. Association with isDirected=true from E3 to E5 "discloses"
R7. Association with isDirected=true from E3 to E2 "schema"
R8. Association with isDirected=true from E1 to E2 "schema"
R9. Association with isDirected=true from E9 to E8 "schema"
R10. Association with isDirected=true from E9 to E5 "discloses"
R11. Association with isDirected=true from E6 to E8 "schema"
R12. Association with isDirected=true from E7 to E1 "includes"
