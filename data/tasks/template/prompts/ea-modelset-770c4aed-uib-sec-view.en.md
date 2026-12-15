Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 11 elements and 13 relationships.
Title: UiB Sec view

Elements:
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

Relationships:
R1. Composition from E11 to E9
R2. Composition from E11 to E10
R3. Serving from E9 to E8
R4. Serving from E8 to E7
R5. Association from E3 to E7
R6. Flow from E3 to E4
R7. Serving from E10 to E4
R8. Association from E10 to E5
R9. Serving from E10 to E6
R10. Access with accessType=Write from E6 to E5
R11. Flow from E6 to E1
R12. Access with accessType=Write from E4 to E5
R13. Access with accessType=Write from E4 to E2
