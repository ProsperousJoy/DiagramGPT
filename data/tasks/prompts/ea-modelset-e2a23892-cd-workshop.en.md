Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 8 elements and 9 relationships.
Title: CD Workshop

Elements:
E1. Node "Ubuntu"
E2. ApplicationComponent "books-ui (AngularJS, Bootstrap, NodeJS)" (inside E1)
E3. ApplicationService "nginx" (inside E1)
E4. ApplicationComponent "Microservice 02" (inside E1)
E5. ApplicationComponent "Microservice 01" (inside E1)
E6. ApplicationComponent "books-service (Scala, Spray, MongoDB)" (inside E1)
E7. ApplicationComponent "Microservice 03" (inside E1)
E8. DataObject "FS" (inside E1)

Relationships:
R1. Association from E3 to E2
R2. Association from E3 to E6
R3. Association from E3 to E5
R4. Association from E3 to E4
R5. Association from E3 to E7
R6. Access with accessType=Write from E6 to E8
R7. Access with accessType=Write from E5 to E8
R8. Access with accessType=Write from E4 to E8
R9. Access with accessType=Write from E7 to E8
