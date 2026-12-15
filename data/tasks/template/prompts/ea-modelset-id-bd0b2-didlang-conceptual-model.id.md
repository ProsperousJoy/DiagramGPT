Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 26 elemen dan 6 hubungan.
Judul: didlang Conceptual Model

Elemen:
E1. Label "*did:colors returns DID Method Registration"
E2. Label "*did:colors:red returns the DID Document associated with the DID Identifier (did:colors:red)"
E3. Label "**did:colors:red causes the DID Agent to return the Swagger definition (or equivalent) for the DID Agent associated with the default (or overriden) URI of the Service EndPoint Entry for the specified DID Identifier (did:colors:red)"
E4. Label "***did:colors:red causes the DID Agent to return the properties (claims) for the DID Object associated with the specificed DID Identifier (did:colors:red) as a Structured Credential from Decentralized Storage"
E5. Label "did:colors:red requests that the DID Identifier is to be verified by a Verification Agent identified by a Verification Agent Service Endpoint in the DID Document associated with the DID Identifier (did:colors:red) according to the Verification Method."
E6. Artifact "did:colors DID Method Registration"
E7. Artifact "did:colors:red DID Document"
E8. Node "Compute Agent Host"
E9. Node "Credential Storage Agent Host"
E10. Node "Verification Agent Host"
E11. Artifact "Verification Method" (di dalam E7)
E12. Artifact "Service Endpoint Entry" (di dalam E7)
E13. TechnologyService "Compute Agent (Service)" (di dalam E8)
E14. Artifact "Service Endpoint Entry" (di dalam E7)
E15. TechnologyService "Credential Storage Agent (Service)" (di dalam E9)
E16. Artifact "Service Endpoint Entry" (di dalam E7)
E17. TechnologyService "Verification Agent (Service)" (di dalam E10)
E18. TechnologyService "DID Method Registry"
E19. Node "Decentralized Ledger"
E20. TechnologyService "DID Document Verifiable Data Registry (VDR)" (di dalam E19)
E21. Label "Creatable/Deletable Entities"
E22. Label "- DID Service Endpoint Entries (in DID Document) - DID Compute Agent deployment onto Agent Hosts (identified by a DID Service Endpoint Entry) - DID Credential Storage Agent deployment onto Agent Hosts (identified by a DID Service Endpoint Entry) - DID Verification Agent deployment onto Agent Hosts (identified by a DID Service Endpoint Entry)"
E23. Label "- DID Method Registry Entries - DID Method Registrations"
E24. Label "- DID Documents"
E25. Label "- CredentialSubject Claims (Updateable)"
E26. Label "- Verification Keys (DID Documents) - Verification Keys (Structured Credentials)"

Hubungan:
R1. Realization dari E7 ke E20
R2. Association dari E12 ke E13
R3. Realization dari E6 ke E18
R4. Association dari E6 ke E7
R5. Association dari E15 ke E14
R6. Association dari E17 ke E16
