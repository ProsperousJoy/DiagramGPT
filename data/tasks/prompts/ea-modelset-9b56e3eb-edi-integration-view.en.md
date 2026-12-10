Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 39 elements and 36 relationships.
Title: EDI Integration View

Elements:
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

Relationships:
R1. Serving from E27 to E23
R2. Composition from E12 to E17
R3. Serving from E12 to E9
R4. Serving from E31 to E26
R5. Serving from E31 to E25
R6. Serving from E34 to E27
R7. Flow from E34 to E29
R8. Composition from E10 to E17
R9. Serving from E10 to E6
R10. Serving from E10 to E7
R11. Composition from E17 to E22
R12. Composition from E17 to E21
R13. Flow from E22 to E26
R14. Specialization from E38 to E37
R15. Serving from E37 to E33
R16. Association from E36 to E37
R17. Specialization from E39 to E37
R18. Flow from E5 to E29
R19. Serving from E32 to E27
R20. Access with accessType=Write from E32 to E36
R21. Composition from E26 to E25
R22. Composition from E26 to E26
R23. Flow from E25 to E21
R24. Flow from E24 to E34
R25. Serving from E18 to E24
R26. Composition from E18 to E17
R27. Serving from E33 to E27
R28. Composition from E11 to E17
R29. Serving from E11 to E8
R30. Serving from E6 to E1
R31. Serving from E6 to E2
R32. Serving from E7 to E3
R33. Serving from E8 to E3
R34. Serving from E8 to E2
R35. Serving from E8 to E1
R36. Serving from E9 to E4
