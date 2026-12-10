Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 54 elemen dan 56 hubungan.
Judul: TDW2022 Software Ecosystem

Elemen:
E1. Label "Trusted Digital Web (TDW2022) Software Digital Ecosystem 0.5"
E2. Label "Global Horizontally & Vertically Scalable Operational DID Infrastructure"
E3. Grouping "DID Document: DID > SEPs"
E4. Grouping "Round-robin/Load-balanced DID Agent Clusters"
E5. Grouping "Decentralized Compute Agents (Object DID IDs)"
E6. TechnologyFunction "Object Property Manager" (di dalam E5)
E7. TechnologyService "Decentralized Compute Agent" (di dalam E5)
E8. TechnologyFunction "Relationship Manager" (di dalam E5)
E9. ApplicationFunction "TDA Mobile or Hosted Processing Agent (Thing DID ID)"
E10. TechnologyInterface "TDW Agent Service Endpoint (copy) (copy)"
E11. Node "TDW Agent Server"
E12. TechnologyService "Decentralized Compute Agent" (di dalam E5)
E13. TechnologyFunction "Business Process Manager" (di dalam E5)
E14. TechnologyFunction "Syncrhonization Engine" (di dalam E5)
E15. TechnologyService "Decentralized Compute Agent" (di dalam E5)
E16. TechnologyFunction "Semantic Reasoning Processor" (di dalam E5)
E17. ApplicationFunction "N4K Mobile UX & Processing Agent (Person DID ID)"
E18. TechnologyService "Local Storage Agent"
E19. TechnologyInterface "TDW Agent Service Endpoint"
E20. Node "TDW Agent Server"
E21. Grouping "Decentralized Storage Agents (Object DID IDs)"
E22. Artifact "Property Storage"
E23. TechnologyService "Decentralized Storage Agent" (di dalam E21)
E24. TechnologyFunction "Decentralized Storage Cluster" (di dalam E21)
E25. Artifact "Property Storage" (di dalam E21)
E26. ApplicationInterface "N4K Marketplace UX (Web Browser)"
E27. ApplicationFunction "TDA Web UX Agent (Marketplace DID ID)"
E28. Artifact "Graph Storage" (di dalam E21)
E29. TechnologyInterface "TDW Agent Service Endpoint"
E30. Node "TDW Agent Server"
E31. TechnologyService "Decentralized Storage Agent" (di dalam E21)
E32. TechnologyFunction "Decentralized Storage Cluster" (di dalam E21)
E33. Artifact "IPFS Storage" (di dalam E21)
E34. TechnologyFunction "Decentralized Storage Cluster" (di dalam E21)
E35. Artifact "Large Blob/Stream Storage" (di dalam E21)
E36. TechnologyService "Decentralized Storage Agent" (di dalam E21)
E37. ApplicationFunction "TDA Hosted Processing Agent (Organization DID ID)"
E38. TechnologyInterface "TDW Agent Service Endpoint"
E39. Node "TDW Agent Server"
E40. Grouping "Decentralized VDR Agents (Trusted Global Registry Entry DID IDs)"
E41. TechnologyService "Decentralized VDR Agent" (di dalam E40)
E42. TechnologyFunction "Decentralized DID Registry" (di dalam E40)
E43. Artifact "VDR Ledger" (di dalam E40)
E44. TechnologyFunction "Decentralized SEP Registry" (di dalam E40)
E45. TechnologyInterface "TDW Agent Service Endpoint"
E46. Node "TDW Agent Server"
E47. TechnologyService "Decentralized VDR Agent" (di dalam E40)
E48. Artifact "VDR Ledger" (di dalam E40)
E49. TechnologyFunction "Decentralized Revocation List" (di dalam E40)
E50. TechnologyService "Decentralized VDR Agent" (di dalam E40)
E51. TechnologyFunction "Decentralized Smart Contract Registry" (di dalam E40)
E52. Artifact "VDR Ledger" (di dalam E40)
E53. Label "Digital Ecosystem - an interdependent group of actors (enteprises, people, and things) sharing standardized digital platforms to acheive a mutually beneificial purpose. [Gartner]"
E54. Label "Trusted Digital Assistants (TDA) are processing agents with embedded local storage agent capabilitiess for DID IDs associated with People, Organizations, Things, and Marketplaces. Processing Agents and Storage Agents are associated with DID IDs associated with Objects. Verifiable Data Registry (VDR) Agents are for managing entries stored in a variety of trusted global registries."

Hubungan:
R1. Realization dari E24 ke E31
R2. Realization dari E32 ke E31
R3. Serving dari E36 ke E16
R4. Serving dari E36 ke E14
R5. Serving dari E36 ke E13 "DIDCOMM/HTTP"
R6. Serving dari E36 ke E8
R7. Serving dari E36 ke E6
R8. Realization dari E34 ke E31
R9. Realization dari E42 ke E47
R10. Realization dari E44 ke E47
R11. Realization dari E49 ke E47
R12. Realization dari E51 ke E47
R13. Realization dari E6 ke E12
R14. Realization dari E8 ke E12
R15. Realization dari E13 ke E12
R16. Realization dari E14 ke E12
R17. Realization dari E16 ke E12
R18. Assignment dari E20 ke E19
R19. Realization dari E20 ke E15
R20. Realization dari E20 ke E23
R21. Realization dari E20 ke E12
R22. Realization dari E20 ke E31
R23. Serving dari E19 ke E17 "DIDCOMM"
R24. Serving dari E19 ke E9 "DIDCOMM"
R25. Serving dari E10 ke E17 "DIDCOMM"
R26. Serving dari E10 ke E9 "DIDCOMM"
R27. Serving dari E29 ke E27 "DIDCOMM"
R28. Serving dari E29 ke E17 "DIDCOMM"
R29. Serving dari E45 ke E37 "DIDCOMM"
R30. Serving dari E45 ke E17 "DIDCOMM"
R31. Serving dari E45 ke E27 "DIDCOMM"
R32. Assignment dari E46 ke E45
R33. Realization dari E46 ke E50
R34. Realization dari E46 ke E41
R35. Realization dari E46 ke E47
R36. Assignment dari E11 ke E10
R37. Realization dari E11 ke E7
R38. Realization dari E11 ke E12
R39. Realization dari E11 ke E15
R40. Assignment dari E30 ke E29
R41. Realization dari E30 ke E23
R42. Realization dari E30 ke E31
R43. Realization dari E30 ke E36
R44. Serving dari E38 ke E37 "DIDCOMM"
R45. Serving dari E38 ke E27 "DIDCOMM"
R46. Serving dari E38 ke E17 "DIDCOMM"
R47. Serving dari E38 ke E9 "DIDCOMM"
R48. Assignment dari E39 ke E38
R49. Realization dari E39 ke E36
R50. Realization dari E39 ke E41
R51. Realization dari E39 ke E31
R52. Realization dari E39 ke E47
R53. Serving dari E27 ke E26 "Web UX"
R54. Triggering dari E17 ke E27 "DIDCOMM/HTTP"
R55. Triggering dari E37 ke E27 "DIDCOMM/HTTP"
R56. Serving dari E18 ke E17 "Local, Synchronous"
