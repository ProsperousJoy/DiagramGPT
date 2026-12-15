Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 31 elemen dan 11 hubungan.
Judul: Ethereum

Elemen:
E1. ApplicationComponent "Addtional services"
E2. ApplicationComponent "Ethereum blockchain"
E3. ApplicationCollaboration "Gas price estimation" (di dalam E1)
E4. Artifact "Block" (di dalam E2)
E5. ApplicationInterface "https://ethgasstation.info/json/ethgasAPI.json" (di dalam E3)
E6. Device "PC"
E7. ApplicationComponent "Browser" (di dalam E6)
E8. Node "Local Node" (di dalam E6)
E9. ApplicationFunction "Application" (di dalam E7)
E10. ApplicationCollaboration "Token value" (di dalam E1)
E11. TechnologyInterface "Local RPC" (di dalam E8)
E12. Artifact "Block" (di dalam E2)
E13. ApplicationFunction "web3.js library" (di dalam E7)
E14. ApplicationInterface "https://api.coingecko.com/api/v3/simple/token_price/ethereum" (di dalam E10)
E15. ApplicationFunction "Metamask" (di dalam E7)
E16. Artifact "Keys" (di dalam E15)
E17. ApplicationCollaboration "Contract registry" (di dalam E1)
E18. Node "Node" (di dalam E2)
E19. ApplicationInterface "https://mainnet.infura.io/eth-contract-registry" (di dalam E17)
E20. BusinessActor "User"
E21. ApplicationCollaboration "Contract source" (di dalam E1)
E22. Device "PC / smartphone"
E23. ApplicationInterface "https://etherscan.io" (di dalam E21)
E24. Node "Mining node" (di dalam E2)
E25. ApplicationComponent "Browser" (di dalam E22)
E26. ApplicationFunction "Application" (di dalam E25)
E27. ApplicationFunction "web3.js library" (di dalam E25)
E28. ApplicationCollaboration "Blockchain access" (di dalam E1)
E29. ApplicationFunction "Metamask" (di dalam E25)
E30. ApplicationInterface "https://mainnet.infura.io/" (di dalam E28)
E31. Artifact "Keys" (di dalam E29)

Hubungan:
R1. Serving dari E6 ke E20
R2. Serving dari E13 ke E9
R3. Serving dari E15 ke E13
R4. Association dari E8 ke E18 "Port: 30303"
R5. Serving dari E11 ke E13 "JSON-RPC Port: 8545"
R6. Serving dari E2 ke E28
R7. Association dari E12 ke E4
R8. Serving dari E22 ke E20
R9. Serving dari E27 ke E26
R10. Serving dari E29 ke E27
R11. Serving dari E28 ke E29 "JSON-RPC Port: 8545"
