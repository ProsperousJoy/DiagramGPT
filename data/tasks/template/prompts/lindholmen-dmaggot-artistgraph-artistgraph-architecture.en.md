Draw the following UML diagram in UML XMI. It has 6 elements and 4 relationships.
Title: ArtistGraph Architecture

Elements:
E1. Component "Miner"
E2. Component "Shell"
E3. Package "Plugins"
E4. Component "Infobox Plugin" (inside E3)
E5. Interface "mine"
E6. Interface "get_nodes"

Relationships:
R1. InterfaceRealization from E1 to E5 "Realization1"
R2. Usage from E2 to E5 "Usage0"
R3. InterfaceRealization from E4 to E6 "Realization0"
R4. Usage from E1 to E6 "Usage1"
