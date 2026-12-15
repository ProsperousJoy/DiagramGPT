Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 36 elements and 33 relationships.
Title: 1.2.2. Motivation - User mapping

Elements:
E1. Container "Requirements (Use cases & Architecture characteristics)"
E2. Requirement "UC04. [HARD] As a User I want to connect to another users"
E3. Requirement "AC.MOD.01. [Assumption] Integrate with another social media in less than two agile iterations"
E4. Requirement "UC05. [HARD] As a user I want to share information about my profile in social media"
E5. Requirement "AC.USA.03. [Assumption] Omnichannel experience" (inside E1)
E6. Requirement "AC.SEC.01. Secure information"
E7. Requirement "AC.SEC.02. End User AAA"
E8. Requirement "AC.SCA.01. [Assumption] Start with little use rate (Friends and Family) and scalate the solution as usage rate increase"
E9. Requirement "AC.STA.02. [Assumption] Uptime 99,95% from saturday to sunday from 7AM to 11:59PM"
E10. Requirement "UC10. As an officer I want to find charities where I can gift the points"
E11. Requirement "AC.STA.01. [Assumption] Uptime 99.95% from monday to friday 9AM to 10PM"
E12. Requirement "UC08. [HARD] As a user i want to opt-in and out of push notifications"
E13. Requirement "AC.USA.02. Mobile App Usability"
E14. Requirement "AC.SEC.03. Device linking"
E15. Requirement "UC06. [HARD] As HeyBlue Admin I want the app to track the location of the users"
E16. Requirement "UC18. As heyBlue Admin I want to know the users zip codes to share revenues with community in the user area"
E17. Requirement "UC09. As a civilian I want to find retail stablishments to redeem my points"
E18. Requirement "UC17. As a community member I want to see how many connections each participating officer has made"
E19. Requirement "UC07. [OPTION] As a user I want to connect to my social media profile"
E20. Requirement "AC.USA.01. Web App Usability"
E21. Container "Reference model domain & business functions"
E22. BusinessFunction "2. User"
E23. BusinessFunction "2.1. Identity" (inside E22)
E24. BusinessFunction "2.2. Addressing" (inside E22)
E25. BusinessFunction "2.3. Social Graph" (inside E22)
E26. BusinessFunction "2.4. Profile" (inside E22)
E27. Container "Constraints"
E28. Constraint "CONS.01. The cost should be as little as possible" (inside E27)
E29. Constraint "CONS.05. [Assumption] There is no restriction about technology" (inside E27)
E30. Constraint "CONS.04. The officer location feature must be implemented in a way that ensure the officer confidence on its privacy, non disclosure and safety" (inside E27)
E31. Constraint "CONS.06. [Assumption] Define a solution that evolve with a team" (inside E27)
E32. Constraint "CONS.02. Application should be mobile and web" (inside E27)
E33. Constraint "CONS.07. Compliance with GDPR" (inside E27)
E34. Constraint "CONS.03. The solution should be limited to USA cities (by Zip Codes)" (inside E27)
E35. Constraint "CONS.08. Solution should be launched on september 11, 2023" (inside E27)
E36. Label "This view represents the constraints and requirements that have influence over a specific reference business function or entire reference business domain"

Relationships:
R1. Realization from E22 to E28
R2. Realization from E22 to E32
R3. Realization from E22 to E29
R4. Realization from E22 to E31
R5. Realization from E22 to E33
R6. Realization from E22 to E35
R7. Realization from E22 to E8
R8. Realization from E22 to E11
R9. Realization from E22 to E9
R10. Realization from E22 to E20
R11. Realization from E22 to E13
R12. Realization from E22 to E5
R13. Realization from E23 to E4
R14. Realization from E23 to E2
R15. Realization from E23 to E6
R16. Realization from E23 to E7
R17. Realization from E23 to E14
R18. Realization from E24 to E15
R19. Realization from E24 to E16
R20. Realization from E24 to E34
R21. Realization from E24 to E30
R22. Realization from E24 to E3
R23. Realization from E25 to E2
R24. Realization from E25 to E17
R25. Realization from E25 to E10
R26. Realization from E25 to E18
R27. Realization from E26 to E4
R28. Realization from E26 to E19
R29. Realization from E26 to E12
R30. Realization from E26 to E3
R31. Association from E20 to E13
R32. Association from E20 to E5
R33. Association from E13 to E5
