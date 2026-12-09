Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 22 elements and 8 relationships.
Title: Process Model: Continuous Deployment

Elements:
E1. Label "Canary or blue/green deployment? Deployment Driven by CI/CD pipeline? How much is automated vs. manual?"
E2. Label "What is in pipeline? Functional Testing? App/Infra Security Testing? Operations Testing? Performance Testing? Resiliancy Testing?"
E3. Container "Non-Production Environment"
E4. TechnologyService "Team Docker Registry"
E5. TechnologyService "Team Source Code"
E6. TechnologyService "Team CI/CD Tool"
E7. Container "Production Americas"
E8. Container "Developer Environment"
E9. TechnologyService "Docker Registry" (inside E7)
E10. TechnologyService "Docker Registry" (inside E8)
E11. Container "Non-production Environment"
E12. Label "- On checkin to Team Source Code 1. Tag, Pull and Build Code 2. Push image to Team Docker Regsitry 3. Pull Image and Test Code 4. Tag/Promote Container Image"
E13. Container "Production EMEA"
E14. TechnologyService "Docker Registry" (inside E13)
E15. TechnologyService "Docker Registry" (inside E11)
E16. TechnologyService "Source Control" (inside E8)
E17. Container "Production Asia Pacific"
E18. TechnologyService "Docker Registry" (inside E17)
E19. TechnologyService "CI/CD Tool" (inside E8)
E20. Label "- When ready 1. Pull Container Image 2. Run Container Image"
E21. Label "- When ready 1. Pull Container Image 2. Run Container Image"
E22. Label "1. Download team code 2. Write test 3. Write code 4. Pass test 5. Merge to team code"

Relationships:
R1. Line from E8 to E12
R2. Line from E11 to E21
R3. Line from E11 to E7
R4. Line from E11 to E13
R5. Line from E11 to E17
R6. Line from E22 to E8
R7. Line from E12 to E11
R8. Line from E20 to E13
