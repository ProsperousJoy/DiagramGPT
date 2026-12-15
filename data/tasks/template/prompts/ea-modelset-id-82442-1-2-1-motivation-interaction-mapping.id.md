Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 32 elemen dan 35 hubungan.
Judul: 1.2.1. Motivation - Interaction mapping

Elemen:
E1. Container "Requirements (Use cases & Architecture characteristics)"
E2. Requirement "UC07. [OPTION] As a user I want to connect to my social media profile"
E3. Requirement "AC.SCA.01. [Assumption] Start with little use rate (Friends and Family) and scalate the solution as usage rate increase"
E4. Requirement "AC.CON.02. A connection can only happen if the community member and the police officer are within a 10 ft distance from each other"
E5. Requirement "UC10. As an officer I want to find charities where I can gift the points"
E6. Requirement "UC09. As a civilian I want to find retail stablishments to redeem my points"
E7. Requirement "AC.USA.03. [Assumption] Omnichannel experience" (di dalam E1)
E8. Requirement "UC16. As an officer or community member I want to connect with each other using QR Codes"
E9. Requirement "AC.CON.01. Users can only have one connection per officer per 24 hours period."
E10. Requirement "AC.USA.02. Mobile App Usability" (di dalam E1)
E11. Requirement "UC04. [HARD] As a User I want to connect to another users"
E12. Requirement "AC.USA.01. Web App Usability" (di dalam E1)
E13. Requirement "UC05. [HARD] As a user I want to share information about my profile in social media" (di dalam E1)
E14. Requirement "AC.MOD.01. [Assumption] Integrate with another social media in less than two agile iterations" (di dalam E1)
E15. Requirement "UC19. As a civilian I want to say hi to a police officer to gain points" (di dalam E1)
E16. Requirement "AC.STA.01. [Assumption] Uptime 99.95% from monday to friday 9AM to 10PM" (di dalam E1)
E17. Requirement "AC.STA.02. [Assumption] Uptime 99,95% from saturday to sunday from 7AM to 11:59PM" (di dalam E1)
E18. Requirement "AC.SEC.04. Community members find the officers that are willing to connect, officers cannot find the community members" (di dalam E1)
E19. Requirement "AC.PER.01. [Assumption] Connection between police officer and civilians should be stablished in less than 5 seconds from the civilian intention" (di dalam E1)
E20. Container "Reference model domain & business functions"
E21. BusinessFunction "1. Interaction"
E22. BusinessFunction "1.1. Sharing" (di dalam E21)
E23. BusinessFunction "1.2. Messaging" (di dalam E21)
E24. BusinessFunction "1.3. Collaboration" (di dalam E21)
E25. BusinessFunction "1.4. Connection" (di dalam E21)
E26. Container "Constraints"
E27. Constraint "CONS.01. The cost should be as little as possible" (di dalam E26)
E28. Constraint "CONS.08. Solution should be launched on september 11, 2023" (di dalam E26)
E29. Constraint "CONS.02. Application should be mobile and web" (di dalam E26)
E30. Constraint "CONS.07. Compliance with GDPR" (di dalam E26)
E31. Constraint "CONS.05. [Assumption] There is no restriction about technology" (di dalam E26)
E32. Label "This view represents the constraints and requirements that have influence over a specific reference business function or entire reference business domain"

Hubungan:
R1. Association dari E12 ke E10
R2. Association dari E12 ke E7
R3. Association dari E10 ke E7
R4. Realization dari E21 ke E27
R5. Realization dari E21 ke E16
R6. Realization dari E21 ke E17
R7. Realization dari E21 ke E29
R8. Realization dari E21 ke E30
R9. Realization dari E21 ke E28
R10. Realization dari E21 ke E31
R11. Realization dari E21 ke E12
R12. Realization dari E21 ke E10
R13. Realization dari E21 ke E7
R14. Realization dari E23 ke E15
R15. Realization dari E23 ke E8
R16. Realization dari E23 ke E14
R17. Realization dari E23 ke E3
R18. Realization dari E22 ke E13
R19. Realization dari E22 ke E2
R20. Realization dari E22 ke E14
R21. Realization dari E22 ke E3
R22. Realization dari E24 ke E5
R23. Realization dari E24 ke E6
R24. Realization dari E24 ke E9
R25. Realization dari E24 ke E4
R26. Realization dari E24 ke E3
R27. Realization dari E24 ke E18
R28. Realization dari E25 ke E11
R29. Realization dari E25 ke E2
R30. Realization dari E25 ke E6
R31. Realization dari E25 ke E5
R32. Realization dari E25 ke E4
R33. Realization dari E25 ke E19
R34. Realization dari E25 ke E3
R35. Realization dari E25 ke E18
