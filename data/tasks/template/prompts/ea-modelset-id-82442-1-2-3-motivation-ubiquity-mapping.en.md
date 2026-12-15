Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 23 elements and 18 relationships.
Title: 1.2.3. Motivation - Ubiquity mapping

Elements:
E1. Container "Requirements (Use cases & Architecture characteristics)"
E2. Requirement "AC.USA.01. Web App Usability"
E3. Requirement "UC06. [HARD] As HeyBlue Admin I want the app to track the location of the users"
E4. Requirement "AC.CON.02. A connection can only happen if the community member and the police officer are within a 10 ft distance from each other"
E5. Requirement "AC.USA.03. [Assumption] Omnichannel experience" (inside E1)
E6. Requirement "AC.USA.02. Mobile App Usability"
E7. Requirement "UC04. [HARD] As a User I want to connect to another users"
E8. Requirement "AC.CON.03. [HARD] Officers location must automatically shut off after 15 minutes"
E9. Requirement "AC.SEC.03. Device linking" (inside E1)
E10. Container "Reference model domain & business functions"
E11. BusinessFunction "3. Ubiquity" (inside E10)
E12. BusinessFunction "3.1. Location" (inside E11)
E13. BusinessFunction "3.2. Device" (inside E11)
E14. Container "Constraints"
E15. Constraint "CONS.01. The cost should be as little as possible" (inside E14)
E16. Constraint "CONS.03. The solution should be limited to USA cities (by Zip Codes)" (inside E14)
E17. Constraint "CONS.05. [Assumption] There is no restriction about technology" (inside E14)
E18. Constraint "CONS.07. Compliance with GDPR" (inside E14)
E19. Constraint "CONS.02. Application should be mobile and web" (inside E14)
E20. Constraint "CONS.04. The officer location feature must be implemented in a way that ensure the officer confidence on its privacy, non disclosure and safety" (inside E14)
E21. Constraint "CONS.06. [Assumption] Define a solution that evolve with a team" (inside E14)
E22. Constraint "CONS.08. Solution should be launched on september 11, 2023" (inside E14)
E23. Label "This view represents the constraints and requirements that have influence over a specific reference business function or entire reference business domain"

Relationships:
R1. Realization from E11 to E22
R2. Realization from E11 to E15
R3. Realization from E11 to E18
R4. Realization from E11 to E19
R5. Realization from E11 to E17
R6. Realization from E11 to E21
R7. Realization from E11 to E2
R8. Realization from E11 to E6
R9. Realization from E11 to E5
R10. Realization from E12 to E7
R11. Realization from E12 to E3
R12. Realization from E12 to E4
R13. Realization from E12 to E8
R14. Realization from E12 to E20
R15. Realization from E12 to E16
R16. Realization from E13 to E9
R17. Association from E4 to E8
R18. Association from E2 to E6
