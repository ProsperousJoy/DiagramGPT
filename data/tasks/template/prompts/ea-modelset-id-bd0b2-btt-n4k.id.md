Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 8 hubungan.
Judul: BTT N4K

Elemen:
E1. Label "BlueToqueTools Nickel for a Kiss (N4K) Software Architecture 0.2"
E2. Container "BTTN4KMobileAgent.exe"
E3. ApplicationFunction "N4K Mobile UX & Processing Agent (Person DID ID)" (di dalam E2)
E4. TechnologyService "Local Storage Agent" (di dalam E2)
E5. Artifact "Property Storage" (di dalam E2)
E6. Container "BTTN4KMarketplaceProcessingAgent.exe"
E7. ApplicationFunction "N4K Marketplace Processing Agent (Marketplace DID ID)" (di dalam E6)
E8. TechnologyService "Local Storage Agent" (di dalam E6)
E9. Artifact "Property Storage" (di dalam E6)
E10. Container "BTTN4KMarketplaceWebUX.exe"
E11. ApplicationInterface "N4K Marketplace UX (Web Browser)"
E12. ApplicationFunction "N4K Marketplace Web UX Agent (Marketplace DID ID)" (di dalam E10)
E13. TechnologyService "Local Storage Agent" (di dalam E10)
E14. Artifact "Property Storage" (di dalam E10)

Hubungan:
R1. Serving dari E4 ke E3 "Local, Synchronous"
R2. Triggering dari E3 ke E7 "DIDCOMM/HTTP"
R3. Serving dari E8 ke E7 "Local, Synchronous"
R4. Serving dari E7 ke E12 "DIDCOMM/HTTP"
R5. Serving dari E7 ke E3 "DIDCOMM/HTTP"
R6. Serving dari E13 ke E12 "Local, Synchronous"
R7. Serving dari E12 ke E11 "Web UX"
R8. Serving dari E12 ke E7 "DIDCOMM/HTTP"
