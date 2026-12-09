Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 32 elements and 35 relationships.
Title: 1.2.1. Motivation - Interaction mapping

Elements:
E1. Container "Requirements (Use cases & Architecture characteristics)"
E2. Requirement "UC07. [OPTION] As a user I want to connect to my social media profile"
E3. Requirement "AC.SCA.01. [Assumption] Start with little use rate (Friends and Family) and scalate the solution as usage rate increase"
E4. Requirement "AC.CON.02. A connection can only happen if the community member and the police officer are within a 10 ft distance from each other"
E5. Requirement "UC10. As an officer I want to find charities where I can gift the points"
E6. Requirement "UC09. As a civilian I want to find retail stablishments to redeem my points"
E7. Requirement "AC.USA.03. [Assumption] Omnichannel experience" (inside E1)
E8. Requirement "UC16. As an officer or community member I want to connect with each other using QR Codes"
E9. Requirement "AC.CON.01. Users can only have one connection per officer per 24 hours period."
E10. Requirement "AC.USA.02. Mobile App Usability" (inside E1)
E11. Requirement "UC04. [HARD] As a User I want to connect to another users"
E12. Requirement "AC.USA.01. Web App Usability" (inside E1)
E13. Requirement "UC05. [HARD] As a user I want to share information about my profile in social media" (inside E1)
E14. Requirement "AC.MOD.01. [Assumption] Integrate with another social media in less than two agile iterations" (inside E1)
E15. Requirement "UC19. As a civilian I want to say hi to a police officer to gain points" (inside E1)
E16. Requirement "AC.STA.01. [Assumption] Uptime 99.95% from monday to friday 9AM to 10PM" (inside E1)
E17. Requirement "AC.STA.02. [Assumption] Uptime 99,95% from saturday to sunday from 7AM to 11:59PM" (inside E1)
E18. Requirement "AC.SEC.04. Community members find the officers that are willing to connect, officers cannot find the community members" (inside E1)
E19. Requirement "AC.PER.01. [Assumption] Connection between police officer and civilians should be stablished in less than 5 seconds from the civilian intention" (inside E1)
E20. Container "Reference model domain & business functions"
E21. BusinessFunction "1. Interaction"
E22. BusinessFunction "1.1. Sharing" (inside E21)
E23. BusinessFunction "1.2. Messaging" (inside E21)
E24. BusinessFunction "1.3. Collaboration" (inside E21)
E25. BusinessFunction "1.4. Connection" (inside E21)
E26. Container "Constraints"
E27. Constraint "CONS.01. The cost should be as little as possible" (inside E26)
E28. Constraint "CONS.08. Solution should be launched on september 11, 2023" (inside E26)
E29. Constraint "CONS.02. Application should be mobile and web" (inside E26)
E30. Constraint "CONS.07. Compliance with GDPR" (inside E26)
E31. Constraint "CONS.05. [Assumption] There is no restriction about technology" (inside E26)
E32. Label "This view represents the constraints and requirements that have influence over a specific reference business function or entire reference business domain"

Relationships:
R1. Association from E12 to E10
R2. Association from E12 to E7
R3. Association from E10 to E7
R4. Realization from E21 to E27
R5. Realization from E21 to E16
R6. Realization from E21 to E17
R7. Realization from E21 to E29
R8. Realization from E21 to E30
R9. Realization from E21 to E28
R10. Realization from E21 to E31
R11. Realization from E21 to E12
R12. Realization from E21 to E10
R13. Realization from E21 to E7
R14. Realization from E23 to E15
R15. Realization from E23 to E8
R16. Realization from E23 to E14
R17. Realization from E23 to E3
R18. Realization from E22 to E13
R19. Realization from E22 to E2
R20. Realization from E22 to E14
R21. Realization from E22 to E3
R22. Realization from E24 to E5
R23. Realization from E24 to E6
R24. Realization from E24 to E9
R25. Realization from E24 to E4
R26. Realization from E24 to E3
R27. Realization from E24 to E18
R28. Realization from E25 to E11
R29. Realization from E25 to E2
R30. Realization from E25 to E6
R31. Realization from E25 to E5
R32. Realization from E25 to E4
R33. Realization from E25 to E19
R34. Realization from E25 to E3
R35. Realization from E25 to E18
