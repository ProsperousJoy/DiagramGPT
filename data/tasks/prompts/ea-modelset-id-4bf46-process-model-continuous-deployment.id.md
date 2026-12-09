Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 22 elemen dan 8 hubungan.
Judul: Process Model: Continuous Deployment

Elemen:
E1. Label "Canary or blue/green deployment? Deployment Driven by CI/CD pipeline? How much is automated vs. manual?"
E2. Label "What is in pipeline? Functional Testing? App/Infra Security Testing? Operations Testing? Performance Testing? Resiliancy Testing?"
E3. Container "Non-Production Environment"
E4. TechnologyService "Team Docker Registry"
E5. TechnologyService "Team Source Code"
E6. TechnologyService "Team CI/CD Tool"
E7. Container "Production Americas"
E8. Container "Developer Environment"
E9. TechnologyService "Docker Registry" (di dalam E7)
E10. TechnologyService "Docker Registry" (di dalam E8)
E11. Container "Non-production Environment"
E12. Label "- On checkin to Team Source Code 1. Tag, Pull and Build Code 2. Push image to Team Docker Regsitry 3. Pull Image and Test Code 4. Tag/Promote Container Image"
E13. Container "Production EMEA"
E14. TechnologyService "Docker Registry" (di dalam E13)
E15. TechnologyService "Docker Registry" (di dalam E11)
E16. TechnologyService "Source Control" (di dalam E8)
E17. Container "Production Asia Pacific"
E18. TechnologyService "Docker Registry" (di dalam E17)
E19. TechnologyService "CI/CD Tool" (di dalam E8)
E20. Label "- When ready 1. Pull Container Image 2. Run Container Image"
E21. Label "- When ready 1. Pull Container Image 2. Run Container Image"
E22. Label "1. Download team code 2. Write test 3. Write code 4. Pass test 5. Merge to team code"

Hubungan:
R1. Line dari E8 ke E12
R2. Line dari E11 ke E21
R3. Line dari E11 ke E7
R4. Line dari E11 ke E13
R5. Line dari E11 ke E17
R6. Line dari E22 ke E8
R7. Line dari E12 ke E11
R8. Line dari E20 ke E13
