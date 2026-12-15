Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 22 elements and 18 relationships.
Title: O. vs. BP. vs. WP. - SUP.7 Documentation

Elements:
E1. BusinessProcess "SUP.7.BP1 Develop a documentation management strategy"
E2. BusinessProcess "SUP.7.BP2 Establish standards for documentation"
E3. BusinessProcess "SUP.7.BP3 Specify documentation requirements"
E4. BusinessProcess "SUP.7.BP4 Identify the relevant documentation to be produced"
E5. BusinessProcess "SUP.7.BP5 Develop documentation"
E6. BusinessProcess "SUP.7.BP6 Check documentation"
E7. BusinessProcess "SUP.7.BP7 Distribute documentation"
E8. BusinessProcess "SUP.7.BP8 Maintain documentation"
E9. Outcome "SUP.7.O.1 A strategy identifying the documentation to be produced during the lifecycle of the product or service is developed"
E10. Outcome "SUP.7.O.2 The standards to be applied for the development of the documentation are identified"
E11. Outcome "SUP.7.O.3 Documentation to be produced by the process or project is identified"
E12. Outcome "SUP.7.O.4 The content and purpose of all documentation is specified, reviewed and approved"
E13. Outcome "SUP.7.O.5 Documentation is developed and made available in accordance with identified standards"
E14. Outcome "SUP.7.O.6 Documentation is maintained in accordance with defined criteria"
E15. BusinessObject "08-26 Documentation plan"
E16. BusinessObject "13-01 Acceptance record"
E17. BusinessObject "13-19 Review Record"
E18. BusinessObject "14-01 Change history"
E19. BusinessObject "14-11 Work product list"
E20. Label "This view answers the following questions: - If I implement and deploy the Base Practice (BP) ***, how can I verify if I did it properly? What outcomes shall be achieved? - If I implement and demploy the Outcome Work Product ***, how can I verify if I did it properly? What outcomes shall be achieved? Scope of this view - Outcomes, Base Practices and their relations for ASPICE process SUP.7 Documentation Latest version and docs can be found here: https://github.com/alef1986/ASPICE-Archi"
E21. Label "Overview - SUP.7 Documentation"
E22. Label "Overview - Process Reference Model"

Relationships:
R1. Realization from E15 to E9
R2. Realization from E15 to E10
R3. Realization from E16 to E12
R4. Realization from E16 to E13
R5. Realization from E17 to E12
R6. Realization from E17 to E13
R7. Realization from E18 to E13
R8. Realization from E18 to E14
R9. Realization from E19 to E11
R10. Realization from E3 to E10
R11. Realization from E2 to E10
R12. Realization from E5 to E12
R13. Realization from E5 to E13
R14. Realization from E4 to E11
R15. Realization from E1 to E9
R16. Realization from E6 to E13
R17. Realization from E7 to E13
R18. Realization from E8 to E14
