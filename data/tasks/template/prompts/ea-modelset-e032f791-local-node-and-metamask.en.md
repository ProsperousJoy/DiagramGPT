Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 8 elements and 6 relationships.
Title: Local node and MetaMask

Elements:
E1. ApplicationComponent "Browser"
E2. ApplicationFunction "Metamask"
E3. ApplicationFunction "web3.js library"
E4. BusinessActor "User"
E5. Device "PC"
E6. Node "Local Node" (inside E5)
E7. TechnologyInterface "Local RPC" (inside E6)
E8. Node "Node"

Relationships:
R1. Association from E5 to E1
R2. Serving from E5 to E4
R3. Association from E6 to E8 "Port: 30303"
R4. Serving from E7 to E3 "JSON-RPC Port: 8545"
R5. Assignment from E1 to E2
R6. Serving from E2 to E3
