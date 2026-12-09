Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 31 elements and 11 relationships.
Title: Ethereum

Elements:
E1. ApplicationComponent "Addtional services"
E2. ApplicationComponent "Ethereum blockchain"
E3. ApplicationCollaboration "Gas price estimation" (inside E1)
E4. Artifact "Block" (inside E2)
E5. ApplicationInterface "https://ethgasstation.info/json/ethgasAPI.json" (inside E3)
E6. Device "PC"
E7. ApplicationComponent "Browser" (inside E6)
E8. Node "Local Node" (inside E6)
E9. ApplicationFunction "Application" (inside E7)
E10. ApplicationCollaboration "Token value" (inside E1)
E11. TechnologyInterface "Local RPC" (inside E8)
E12. Artifact "Block" (inside E2)
E13. ApplicationFunction "web3.js library" (inside E7)
E14. ApplicationInterface "https://api.coingecko.com/api/v3/simple/token_price/ethereum" (inside E10)
E15. ApplicationFunction "Metamask" (inside E7)
E16. Artifact "Keys" (inside E15)
E17. ApplicationCollaboration "Contract registry" (inside E1)
E18. Node "Node" (inside E2)
E19. ApplicationInterface "https://mainnet.infura.io/eth-contract-registry" (inside E17)
E20. BusinessActor "User"
E21. ApplicationCollaboration "Contract source" (inside E1)
E22. Device "PC / smartphone"
E23. ApplicationInterface "https://etherscan.io" (inside E21)
E24. Node "Mining node" (inside E2)
E25. ApplicationComponent "Browser" (inside E22)
E26. ApplicationFunction "Application" (inside E25)
E27. ApplicationFunction "web3.js library" (inside E25)
E28. ApplicationCollaboration "Blockchain access" (inside E1)
E29. ApplicationFunction "Metamask" (inside E25)
E30. ApplicationInterface "https://mainnet.infura.io/" (inside E28)
E31. Artifact "Keys" (inside E29)

Relationships:
R1. Serving from E6 to E20
R2. Serving from E13 to E9
R3. Serving from E15 to E13
R4. Association from E8 to E18 "Port: 30303"
R5. Serving from E11 to E13 "JSON-RPC Port: 8545"
R6. Serving from E2 to E28
R7. Association from E12 to E4
R8. Serving from E22 to E20
R9. Serving from E27 to E26
R10. Serving from E29 to E27
R11. Serving from E28 to E29 "JSON-RPC Port: 8545"
