Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 23 elements and 15 relationships.
Title: 1.3. Architecture Characteristics

Elements:
E1. Container "Usability Characteristics"
E2. Container "Security Characteristics"
E3. Requirement "AC.USA.01. Web App Usability" (inside E1)
E4. Requirement "AC.USA.02. Mobile App Usability" (inside E1)
E5. Requirement "AC.SEC.01. Secure information" (inside E2)
E6. Requirement "AC.SEC.02. End User AAA" (inside E2)
E7. Requirement "AC.USA.03. [Assumption] Omnichannel experience" (inside E1)
E8. Requirement "AC.SEC.03. Device linking" (inside E2)
E9. Requirement "AC.SEC.04. Community members find the officers that are willing to connect, officers cannot find the community members" (inside E2)
E10. Container "Stability Characteristics"
E11. Container "Confidence Characteristics"
E12. Requirement "AC.STA.01. [Assumption] Uptime 99.95% from monday to friday 9AM to 10PM" (inside E10)
E13. Requirement "AC.STA.02. [Assumption] Uptime 99,95% from saturday to sunday from 7AM to 11:59PM" (inside E10)
E14. Requirement "AC.CON.01. Users can only have one connection per officer per 24 hours period." (inside E11)
E15. Requirement "AC.CON.02. A connection can only happen if the community member and the police officer are within a 10 ft distance from each other" (inside E11)
E16. Container "Scalability Characteristics"
E17. Requirement "AC.CON.03. [HARD] Officers location must automatically shut off after 15 minutes" (inside E11)
E18. Requirement "AC.SCA.01. [Assumption] Start with little use rate (Friends and Family) and scalate the solution as usage rate increase" (inside E16)
E19. Container "Performance Characteristics"
E20. Container "Modifiability Characteristics"
E21. Requirement "AC.PER.01. [Assumption] Connection between police officer and civilians should be stablished in less than 5 seconds from the civilian intention" (inside E19)
E22. Requirement "AC.PER.02. [Assumption] Changes in the civilian and police officer score should happen in less than 2 minutes before action (connection, redeption or donation)" (inside E19)
E23. Requirement "AC.MOD.01. [Assumption] Integrate with another social media in less than two agile iterations" (inside E20)

Relationships:
R1. Influence from E5 to E9
R2. Influence from E5 to E8
R3. Influence from E5 to E6
R4. Influence from E5 to E17
R5. Influence from E5 to E14
R6. Association from E3 to E4
R7. Association from E3 to E7
R8. Association from E4 to E7
R9. Association from E15 to E14
R10. Association from E15 to E17
R11. Influence from E12 to E18
R12. Association from E12 to E13
R13. Influence from E13 to E18
R14. Influence from E21 to E18
R15. Influence from E22 to E18
