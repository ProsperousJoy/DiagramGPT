Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 8 relationships.
Title: BTT N4K

Elements:
E1. Label "BlueToqueTools Nickel for a Kiss (N4K) Software Architecture 0.2"
E2. Container "BTTN4KMobileAgent.exe"
E3. ApplicationFunction "N4K Mobile UX & Processing Agent (Person DID ID)" (inside E2)
E4. TechnologyService "Local Storage Agent" (inside E2)
E5. Artifact "Property Storage" (inside E2)
E6. Container "BTTN4KMarketplaceProcessingAgent.exe"
E7. ApplicationFunction "N4K Marketplace Processing Agent (Marketplace DID ID)" (inside E6)
E8. TechnologyService "Local Storage Agent" (inside E6)
E9. Artifact "Property Storage" (inside E6)
E10. Container "BTTN4KMarketplaceWebUX.exe"
E11. ApplicationInterface "N4K Marketplace UX (Web Browser)"
E12. ApplicationFunction "N4K Marketplace Web UX Agent (Marketplace DID ID)" (inside E10)
E13. TechnologyService "Local Storage Agent" (inside E10)
E14. Artifact "Property Storage" (inside E10)

Relationships:
R1. Serving from E4 to E3 "Local, Synchronous"
R2. Triggering from E3 to E7 "DIDCOMM/HTTP"
R3. Serving from E8 to E7 "Local, Synchronous"
R4. Serving from E7 to E12 "DIDCOMM/HTTP"
R5. Serving from E7 to E3 "DIDCOMM/HTTP"
R6. Serving from E13 to E12 "Local, Synchronous"
R7. Serving from E12 to E11 "Web UX"
R8. Serving from E12 to E7 "DIDCOMM/HTTP"
