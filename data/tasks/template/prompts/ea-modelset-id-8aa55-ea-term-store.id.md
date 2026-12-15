Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 15 elemen dan 11 hubungan.
Judul: EA Term Store

Elemen:
E1. BusinessCollaboration "Solution Architecture"
E2. Label "IM and Term Store on QualiWare? Potential HL Solution / Flow"
E3. BusinessCollaboration "Business Architecture"
E4. Grouping "ESDC Tools"
E5. Grouping "PSPC (TermiumPLUS) Team Tools"
E6. DataObject "ESDC-EA Terminology Repository"
E7. DataObject "TermiumPLUS Intake Worksheet"
E8. BusinessCollaboration "Information Architecture"
E9. ApplicationInterface "Term Store User Interface"
E10. BusinessProcess "Export and Map New Content"
E11. ApplicationInterface "TermiumPLUS Web Interface"
E12. BusinessActor "Term Searcher"
E13. AndJunction "Junction"
E14. BusinessCollaboration "Technology Architecture"
E15. BusinessCollaboration "Security Architecture"

Hubungan:
R1. Access dengan accessType=Write dari E1 ke E13
R2. Access dengan accessType=Write dari E3 ke E13
R3. Access dengan accessType=Write dari E8 ke E13
R4. Association dari R3 ke E9
R5. Access dengan accessType=Write dari E14 ke E13
R6. Access dengan accessType=Write dari E15 ke E13
R7. Access dengan accessType=Write dari E9 ke E6
R8. Association dari E6 ke E10
R9. Association dari E10 ke E7
R10. Flow dari E12 ke E11
R11. Access dengan accessType=Write dari E11 ke E7
