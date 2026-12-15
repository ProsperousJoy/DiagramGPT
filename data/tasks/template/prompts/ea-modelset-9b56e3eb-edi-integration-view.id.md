Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 39 elemen dan 36 hubungan.
Judul: EDI Integration View

Elemen:
E1. BusinessActor "Assisted & Unassisted Individuals"
E2. BusinessActor "Employees"
E3. BusinessActor "Employers"
E4. BusinessActor "HBX Staff"
E5. BusinessActor "Trading Partners"
E6. BusinessService "Benefit Enrollment"
E7. BusinessService "Benefit Sponsorship"
E8. BusinessService "Electronic Nofifications"
E9. BusinessService "Benefit Enrollment Admin"
E10. ApplicationComponent "Benefits Marketplace"
E11. ApplicationComponent "Notice Engine"
E12. ApplicationComponent "EDI Database App"
E13. Artifact "ASC X12 EDI Encrypted Message"
E14. Artifact "ASC X12 834 XML"
E15. Artifact "ASC X12 820 XML"
E16. Artifact "SHOP Group XML"
E17. ApplicationComponent "ACApi"
E18. ApplicationComponent "Transport Gateway Engine"
E19. Artifact "SHOP Group Encrypted Message"
E20. Artifact "EDI Functional Error Encrypted Message"
E21. ApplicationInterface "AMQP Subscriber"
E22. ApplicationInterface "AMQP Publisher"
E23. ApplicationService "EDI Transmissioni Service"
E24. ApplicationService "SFTP Protocol"
E25. ApplicationService "RabbitMQ Queue"
E26. ApplicationService "RabbitMQ Exchange"
E27. ApplicationComponent "EDI B2B Gateway"
E28. Artifact "Event CV Doc"
E29. CommunicationNetwork "Internet"
E30. Artifact "Service Request CV Doc"
E31. TechnologyService "RabbitMQ Message Broker"
E32. TechnologyService "Oracle RDBMS"
E33. TechnologyService "File System Service"
E34. TechnologyService "SFTP Service"
E35. Artifact "Service Response CV Doc"
E36. Artifact "EDI Transmission Database"
E37. Artifact "EDI Trading Partner Archive"
E38. Artifact "EDI Group File Archive"
E39. Artifact "EDI Transmission File Archive"

Hubungan:
R1. Serving dari E27 ke E23
R2. Composition dari E12 ke E17
R3. Serving dari E12 ke E9
R4. Serving dari E31 ke E26
R5. Serving dari E31 ke E25
R6. Serving dari E34 ke E27
R7. Flow dari E34 ke E29
R8. Composition dari E10 ke E17
R9. Serving dari E10 ke E6
R10. Serving dari E10 ke E7
R11. Composition dari E17 ke E22
R12. Composition dari E17 ke E21
R13. Flow dari E22 ke E26
R14. Specialization dari E38 ke E37
R15. Serving dari E37 ke E33
R16. Association dari E36 ke E37
R17. Specialization dari E39 ke E37
R18. Flow dari E5 ke E29
R19. Serving dari E32 ke E27
R20. Access dengan accessType=Write dari E32 ke E36
R21. Composition dari E26 ke E25
R22. Composition dari E26 ke E26
R23. Flow dari E25 ke E21
R24. Flow dari E24 ke E34
R25. Serving dari E18 ke E24
R26. Composition dari E18 ke E17
R27. Serving dari E33 ke E27
R28. Composition dari E11 ke E17
R29. Serving dari E11 ke E8
R30. Serving dari E6 ke E1
R31. Serving dari E6 ke E2
R32. Serving dari E7 ke E3
R33. Serving dari E8 ke E3
R34. Serving dari E8 ke E2
R35. Serving dari E8 ke E1
R36. Serving dari E9 ke E4
