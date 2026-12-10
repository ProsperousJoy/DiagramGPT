Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 10 elements and 9 relationships.
Title: Application

Elements:
E1. ApplicationProcess "Automation Process"
E2. ApplicationEvent "Event Publisher"
E3. BusinessActor "User"
E4. ApplicationComponent "Connector"
E5. ApplicationComponent "Web Console"
E6. ApplicationComponent "Agent"
E7. ApplicationInterface "Web API"
E8. ApplicationComponent "Onix HTTP Service"
E9. ApplicationInterface "Data API"
E10. ApplicationComponent "Object Relational Database"

Relationships:
R1. Association from E8 to E7 "abstract"
R2. Association from E8 to E9 "use"
R3. Association from E5 to E7 "call"
R4. Association from E9 to E10 "abstract"
R5. Association from E4 to E7 "call"
R6. Association from E3 to E5 "use"
R7. Association from E1 to E4 "use"
R8. Association from E6 to E2 "publish"
R9. Association from E6 to E7 "call"
