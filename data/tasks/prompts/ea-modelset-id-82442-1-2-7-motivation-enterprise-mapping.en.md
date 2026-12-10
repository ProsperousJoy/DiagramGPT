Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 29 elements and 21 relationships.
Title: 1.2.7. Motivation - Enterprise mapping

Elements:
E1. Container "Requirements (Use cases & Architecture characteristics)"
E2. Requirement "AC.STA.01. [Assumption] Uptime 99.95% from monday to friday 9AM to 10PM"
E3. Requirement "UC21 [Assumption][OPTION] As an investor I want to get information about the financial and accounting statements of the company"
E4. Requirement "UC22 [Assumption][OPTION] as HeyBlue Admin I want to control the financial performance"
E5. Requirement "UC05. [HARD] As a user I want to share information about my profile in social media"
E6. Requirement "UC23[Assumption][OPTION] As IT responsible of HeyBlue I want best practices, tools to ensure an efficient IT Value delivery"
E7. Requirement "AC.STA.02. [Assumption] Uptime 99,95% from saturday to sunday from 7AM to 11:59PM"
E8. Requirement "UC20 [Assumption][OPTION] As a HeyBlue Admin I want to ensure the employee experience, including recruiting, upskilling and lifecycle"
E9. Requirement "AC.SCA.01. [Assumption] Start with little use rate (Friends and Family) and scalate the solution as usage rate increase"
E10. Requirement "UC07. [OPTION] As a user I want to connect to my social media profile"
E11. Requirement "AC.MOD.01. [Assumption] Integrate with another social media in less than two agile iterations"
E12. Requirement "UC24[Assumption][OPTION] As HeyBlue Admin I want to control and manage the risks, mainly the fraud related risks"
E13. Container "Reference model domain & business functions"
E14. BusinessFunction "7. Enterprise"
E15. BusinessFunction "7.1. Investments" (inside E14)
E16. BusinessFunction "7.2. Human Resources" (inside E14)
E17. BusinessFunction "7.3. Regulatory Compliance" (inside E14)
E18. BusinessFunction "7.4. Information Management" (inside E14)
E19. BusinessFunction "7.5. Finance & Treasury" (inside E14)
E20. BusinessFunction "7.6. Integration Management" (inside E14)
E21. BusinessFunction "7.7. Enterprise Wide IT" (inside E14)
E22. BusinessFunction "7.8. Risk & Fraud Management" (inside E14)
E23. Container "Constraints"
E24. Constraint "CONS.01. The cost should be as little as possible"
E25. Constraint "CONS.06. [Assumption] Define a solution that evolve with a team"
E26. Constraint "CONS.08. Solution should be launched on september 11, 2023"
E27. Constraint "CONS.05. [Assumption] There is no restriction about technology"
E28. Constraint "CONS.07. Compliance with GDPR"
E29. Label "This view represents the constraints and requirements that have influence over a specific reference business function or entire reference business domain"

Relationships:
R1. Realization from E14 to E9
R2. Realization from E14 to E2
R3. Realization from E14 to E7
R4. Realization from E14 to E24
R5. Realization from E14 to E27
R6. Realization from E14 to E25
R7. Realization from E14 to E28
R8. Realization from E14 to E26
R9. Realization from E15 to E3
R10. Realization from E16 to E8
R11. Realization from E17 to E28
R12. Realization from E18 to E6
R13. Realization from E19 to E3
R14. Realization from E19 to E4
R15. Realization from E20 to E11
R16. Realization from E20 to E5
R17. Realization from E20 to E10
R18. Realization from E21 to E11
R19. Realization from E21 to E6
R20. Realization from E22 to E12
R21. Association from E2 to E7
