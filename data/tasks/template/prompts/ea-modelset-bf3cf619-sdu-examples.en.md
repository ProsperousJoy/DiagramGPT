Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 23 elements and 29 relationships.
Title: SDU Examples

Elements:
E1. ApplicationComponent "SDU: OneDrive"
E2. Requirement "Support for collaboration"
E3. ApplicationComponent "SDU: NextCloud"
E4. Requirement "Technical data protection must match policy requirements"
E5. Requirement "Support associating protection classification to a dataset"
E6. ApplicationComponent "SDU: Cloud Storage"
E7. ApplicationComponent "SDU: Secure Server"
E8. Requirement "Data processing activities are logged for auditing"
E9. Requirement "Legal metadata"
E10. Requirement "Data must be preserved according to an agreement"
E11. Requirement "Source traceability for data"
E12. ApplicationComponent "SDU: Cloud"
E13. Requirement "Metadata targeted at the designated community"
E14. Requirement "Version control of software environment"
E15. Requirement "Documented execution environment"
E16. Requirement "Metadata describing versions of software in the pipeline and its TRL"
E17. ApplicationComponent "SDU: Cloud Compute"
E18. Requirement "Collection of tools and pipelines"
E19. Requirement "Computing capacity"
E20. Requirement "Validated data handling environment"
E21. Requirement "Stable environment (as buggy as it was)"
E22. Requirement "Easy archiving of working environment"
E23. Requirement "Monitoring and reporting on workflows"

Relationships:
R1. Association from E1 to E4
R2. Association from E3 to E2
R3. Association from E3 to E5
R4. Association from E3 to E8
R5. Association from E3 to E4
R6. Association from E7 to E4
R7. Association from E7 to E5
R8. Association from E7 to E8
R9. Composition from E12 to E6
R10. Composition from E12 to E17
R11. Association from E6 to E8
R12. Association from E6 to E2
R13. Association from E17 to E14
R14. Association from E2 to E1
R15. Association from E5 to E1
R16. Association from E8 to E1
R17. Association from E9 to E3
R18. Association from E9 to E1
R19. Association from E10 to E6
R20. Association from E11 to E6
R21. Association from E13 to E6
R22. Association from E15 to E17
R23. Association from E16 to E17
R24. Association from E18 to E17
R25. Association from E19 to E17
R26. Association from E21 to E17
R27. Association from E20 to E17
R28. Association from E22 to E17
R29. Association from E23 to E17
