Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 15 elements and 11 relationships.
Title: EA Term Store

Elements:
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

Relationships:
R1. Access with accessType=Write from E1 to E13
R2. Access with accessType=Write from E3 to E13
R3. Access with accessType=Write from E8 to E13
R4. Association from R3 to E9
R5. Access with accessType=Write from E14 to E13
R6. Access with accessType=Write from E15 to E13
R7. Access with accessType=Write from E9 to E6
R8. Association from E6 to E10
R9. Association from E10 to E7
R10. Flow from E12 to E11
R11. Access with accessType=Write from E11 to E7
