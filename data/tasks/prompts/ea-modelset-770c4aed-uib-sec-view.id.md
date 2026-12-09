Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 11 elemen dan 13 hubungan.
Judul: UiB Sec view

Elemen:
E1. BusinessActor "uib sec team"
E2. DataObject "api key"
E3. ApplicationInterface "get instance"
E4. ApplicationProcess "collection script"
E5. DataObject "uib instance db"
E6. ApplicationService "webgui"
E7. ApplicationService "report.nrec.no"
E8. ApplicationComponent "haproxy"
E9. Equipment "uib-ha"
E10. Node "tjinfo"
E11. Facility "uib"

Hubungan:
R1. Composition dari E11 ke E9
R2. Composition dari E11 ke E10
R3. Serving dari E9 ke E8
R4. Serving dari E8 ke E7
R5. Association dari E3 ke E7
R6. Flow dari E3 ke E4
R7. Serving dari E10 ke E4
R8. Association dari E10 ke E5
R9. Serving dari E10 ke E6
R10. Access dengan accessType=Write dari E6 ke E5
R11. Flow dari E6 ke E1
R12. Access dengan accessType=Write dari E4 ke E5
R13. Access dengan accessType=Write dari E4 ke E2
