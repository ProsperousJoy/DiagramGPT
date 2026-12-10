Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 31 elements and 31 relationships.
Title: O. vs. BP. vs. WP. - SPL.2 Product Release

Elements:
E1. BusinessProcess "SPL.2.BP1 Define the functional content of releases"
E2. BusinessProcess "SPL.2.BP2 Define release products"
E3. BusinessProcess "SPL.2.BP3 Establish a product release classification and numbering scheme"
E4. BusinessProcess "SPL.2.BP4 Define the build activities and build environment"
E5. BusinessProcess "SPL.2.BP5 Build the release from configured items"
E6. BusinessProcess "SPL.2.BP6 Communicate the type, service level and duration of support for a release"
E7. BusinessProcess "SPL.2.BP7 Determine the delivery media type for the release"
E8. BusinessProcess "SPL.2.BP8 Identify the packaging for the release media"
E9. BusinessProcess "SPL.2.BP9 Define and produce the product release documentation/release notes"
E10. BusinessProcess "SPL.2.BP10 Ensure product release approval before delivery"
E11. BusinessProcess "SPL.2.BP11 Ensure consistency"
E12. BusinessProcess "SPL.2.BP12 Provide a release note"
E13. BusinessProcess "SPL.2.BP13 Deliver the release to the intended customer"
E14. Outcome "SPL.2.O.1 The contents of the product release are determined"
E15. Outcome "SPL.2.O.2 The release is assembled from configured items"
E16. Outcome "SPL.2.O.3 The release documentation is defined and produced"
E17. Outcome "SPL.2.O.4 The release delivery mechanism and media are determined"
E18. Outcome "SPL.2.O.5 Release approval is effected against defined criteria"
E19. Outcome "SPL.2.O.6 The product release is made available to the intended customer"
E20. Outcome "SPL.2.O.7 Confirmation of release is obtained"
E21. BusinessObject "08-16 Release plan"
E22. BusinessObject "11-03 Product release information"
E23. BusinessObject "11-04 Product release package"
E24. BusinessObject "11-07 Temporary solution"
E25. BusinessObject "13-06 Delivery record"
E26. BusinessObject "13-13 Product release approval record"
E27. BusinessObject "15-03 Configuration status report"
E28. BusinessObject "18-06 Product release criteria"
E29. Label "This view answers the following questions: - If I implement and deploy the Base Practice (BP) ***, how can I verify if I did it properly? What outcomes shall be achieved? - If I implement and demploy the Outcome Work Product ***, how can I verify if I did it properly? What outcomes shall be achieved? Scope of this view - Outcomes, Base Practices and their relations for ASPICE process SPL.2 Product Release Latest version and docs can be found here: https://github.com/alef1986/ASPICE-Archi"
E30. Label "Overview - SPL.2 Product Release"
E31. Label "Overview - Process Reference Model"

Relationships:
R1. Realization from E3 to E15
R2. Realization from E2 to E14
R3. Realization from E5 to E15
R4. Realization from E4 to E15
R5. Realization from E1 to E14
R6. Realization from E1 to E16
R7. Realization from E6 to E16
R8. Realization from E7 to E17
R9. Realization from E8 to E17
R10. Realization from E9 to E16
R11. Realization from E10 to E18
R12. Realization from E11 to E18
R13. Realization from E12 to E19
R14. Realization from E13 to E19
R15. Realization from E13 to E20
R16. Realization from E21 to E14
R17. Realization from E21 to E16
R18. Realization from E22 to E14
R19. Realization from E22 to E16
R20. Realization from E22 to E17
R21. Realization from E22 to E19
R22. Realization from E23 to E15
R23. Realization from E23 to E16
R24. Realization from E23 to E19
R25. Realization from E24 to E19
R26. Realization from E25 to E19
R27. Realization from E25 to E20
R28. Realization from E26 to E18
R29. Realization from E27 to E15
R30. Realization from E28 to E18
R31. Realization from E28 to E20
