Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 10 elemen dan 9 hubungan.
Judul: Application

Elemen:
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

Hubungan:
R1. Association dari E8 ke E7 "abstract"
R2. Association dari E8 ke E9 "use"
R3. Association dari E5 ke E7 "call"
R4. Association dari E9 ke E10 "abstract"
R5. Association dari E4 ke E7 "call"
R6. Association dari E3 ke E5 "use"
R7. Association dari E1 ke E4 "use"
R8. Association dari E6 ke E2 "publish"
R9. Association dari E6 ke E7 "call"
