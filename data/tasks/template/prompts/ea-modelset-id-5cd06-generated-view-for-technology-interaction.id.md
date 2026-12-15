Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 11 elemen dan 9 hubungan.
Judul: Generated View for Technology Interaction

Elemen:
E1. SystemSoftware "System Layer"
E2. TechnologyInterface "API"
E3. TechnologyInteraction "Technology Interaction" (di dalam E1)
E4. TechnologyService "Core Service" (di dalam E3)
E5. TechnologyService "Platform Capacity Service" (di dalam E3)
E6. ApplicationComponent "Portal Application"
E7. TechnologyInterface "ABI"
E8. Artifact "Primitive Artifact"
E9. DataObject "Primitive Data Object"
E10. DataObject "Contract Data Object"
E11. Artifact "Contract Artifact"

Hubungan:
R1. Serving dari E2 ke E6
R2. Access dengan accessType=Write dari E7 ke E8
R3. Access dengan accessType=Write dari E7 ke E11
R4. Serving dari E7 ke E3
R5. Association dari E11 ke E10
R6. Association dari E8 ke E9
R7. Realization dari E1 ke E2
R8. Serving dari E5 ke E6
R9. Access dengan accessType=Write dari E6 ke E9
