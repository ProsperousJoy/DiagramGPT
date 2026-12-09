Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 23 elemen dan 29 hubungan.
Judul: SDU Examples

Elemen:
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

Hubungan:
R1. Association dari E1 ke E4
R2. Association dari E3 ke E2
R3. Association dari E3 ke E5
R4. Association dari E3 ke E8
R5. Association dari E3 ke E4
R6. Association dari E7 ke E4
R7. Association dari E7 ke E5
R8. Association dari E7 ke E8
R9. Composition dari E12 ke E6
R10. Composition dari E12 ke E17
R11. Association dari E6 ke E8
R12. Association dari E6 ke E2
R13. Association dari E17 ke E14
R14. Association dari E2 ke E1
R15. Association dari E5 ke E1
R16. Association dari E8 ke E1
R17. Association dari E9 ke E3
R18. Association dari E9 ke E1
R19. Association dari E10 ke E6
R20. Association dari E11 ke E6
R21. Association dari E13 ke E6
R22. Association dari E15 ke E17
R23. Association dari E16 ke E17
R24. Association dari E18 ke E17
R25. Association dari E19 ke E17
R26. Association dari E21 ke E17
R27. Association dari E20 ke E17
R28. Association dari E22 ke E17
R29. Association dari E23 ke E17
