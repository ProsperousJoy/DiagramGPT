Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 6 elemen dan 4 hubungan.
Judul: ArtistGraph Architecture

Elemen:
E1. Component "Miner"
E2. Component "Shell"
E3. Package "Plugins"
E4. Component "Infobox Plugin" (di dalam E3)
E5. Interface "mine"
E6. Interface "get_nodes"

Hubungan:
R1. InterfaceRealization dari E1 ke E5 "Realization1"
R2. Usage dari E2 ke E5 "Usage0"
R3. InterfaceRealization dari E4 ke E6 "Realization0"
R4. Usage dari E1 ke E6 "Usage1"
