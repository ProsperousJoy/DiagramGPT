Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 30 elements and 12 relationships.
Title: Open Source Software Standard

Elements:
E1. Driver "Drivers"
E2. Driver "Mandatory Procedures for Concept Cases for Digital Projects" (inside E1)
E3. Stakeholder "Stakeholder"
E4. Stakeholder "Government of Canada (GC)" (inside E3)
E5. Driver "Use open standards and solutions" (inside E1)
E6. Driver "Mandatory Procedures for Enterprise Architecture Assessment" (inside E1)
E7. Stakeholder "Departments and Agencies" (inside E3)
E8. Stakeholder "Public Servants" (inside E3)
E9. Goal "Goals"
E10. Goal "Contribute to OSS" (inside E9)
E11. Goal "Release source code under Open Source Software licences" (inside E9)
E12. Assessment "Increased use of Open Source Software in the GC"
E13. Value "Develop standards"
E14. Outcome "Develop an Open Source Software Standard"
E15. Constraint "Constraints"
E16. Constraint "Concept Case" (inside E15)
E17. Constraint "Business Requirements" (inside E15)
E18. Constraint "Complies with Digital Principles" (inside E15)
E19. Constraint "The Use of International or Canadian Standards" (inside E15)
E20. Principle "Principles"
E21. Requirement "Requirements"
E22. Principle "Where Appropriate and Where Possible" (inside E20)
E23. Constraint "Flexibility of the License" (inside E15)
E24. Requirement "Define Concept Case & Business Requirement First" (inside E21)
E25. Constraint "The Ability to Distribute the Software" (inside E15)
E26. Constraint "Ability to use for any Purpose" (inside E15)
E27. Requirement "Evaluate Requirements" (inside E21)
E28. Constraint "The Alignment with Open Government" (inside E15)
E29. Constraint "The Ability to Evaluate the Code" (inside E15)
E30. Constraint "Use open standards and open software first" (inside E15)

Relationships:
R1. Realization from E20 to E14 "Realizes"
R2. Association from E9 to E12 "Associated"
R3. Association from E9 to E1 "Associated"
R4. Realization from E14 to E9 "Realizes"
R5. Association from E14 to E12 "Associated"
R6. Realization from E21 to E14
R7. Realization from E21 to E20 "Realizes"
R8. Realization from E15 to E14 "Realizes"
R9. Specialization from E15 to E21 "Specializes"
R10. Association from E1 to E3 "Associated"
R11. Association from E3 to E13 "Associated"
R12. Association from E13 to E14 "Associated"
