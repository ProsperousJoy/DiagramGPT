Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 10 hubungan.
Judul: Application Collaboration

Elemen:
E1. ApplicationComponent "Web Client"
E2. ApplicationComponent "Web Client"
E3. ApplicationCollaboration "GSIP"
E4. ApplicationInterface "HTTP" (di dalam E3)
E5. ApplicationInterface "SPARQL" (di dalam E3)
E6. ApplicationComponent "Linked Data Broker" (di dalam E3)
E7. ApplicationComponent "Linked Data Store" (di dalam E3)
E8. DataObject "Web Resource"
E9. DataObject "Spatial Feature"
E10. DataObject "Metadata"
E11. DataObject "Web Page"
E12. DataObject "Map View"

Hubungan:
R1. Access dengan accessType=Write dari E3 ke E8
R2. Serving dari E7 ke E6
R3. Composition dari E7 ke E5
R4. Composition dari E6 ke E4
R5. Serving dari E4 ke E1
R6. Serving dari E5 ke E2
R7. Specialization dari E9 ke E8
R8. Specialization dari E10 ke E8
R9. Specialization dari E11 ke E8
R10. Specialization dari E12 ke E8
