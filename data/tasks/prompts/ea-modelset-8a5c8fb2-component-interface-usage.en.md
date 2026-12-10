Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 22 elements and 28 relationships.
Title: Component interface usage

Elements:
E1. ApplicationComponent "Data Consumer System"
E2. ApplicationComponent "Semantic Service"
E3. ApplicationComponent "Data Provider System"
E4. ApplicationInterface "SSi"
E5. ApplicationComponent "TOOP Connector"
E6. ApplicationComponent "TOOP Connector"
E7. ApplicationInterface "REST query"
E8. ApplicationComponent "TOOP Directory"
E9. ApplicationInterface "SMP backend interface (copy)"
E10. ApplicationInterface "SMP REST binding (copy)"
E11. ApplicationInterface "SMP REST binding"
E12. ApplicationInterface "SMP backend interface"
E13. ApplicationComponent "SMP (DC)"
E14. ApplicationComponent "SMP (DP)"
E15. ApplicationInterface "SMP registration interface"
E16. ApplicationInterface "Gateway back-end interface"
E17. ApplicationInterface "Gateway back-end interface (copy)"
E18. ApplicationComponent "BDXL"
E19. ApplicationComponent "AS Access Point (DC)"
E20. ApplicationInterface "AS4"
E21. ApplicationComponent "AS Access Point (DP)"
E22. ApplicationInterface "AS4"

Relationships:
R1. Aggregation from E1 to E5
R2. Composition from E3 to E6
R3. Composition from E13 to E10
R4. Composition from E13 to E9
R5. Composition from E14 to E11
R6. Composition from E14 to E12
R7. Composition from E8 to E7
R8. Composition from E19 to E22
R9. Composition from E19 to E16
R10. Composition from E21 to E20
R11. Composition from E21 to E17
R12. Composition from E2 to E4
R13. Composition from E18 to E15
R14. Serving from E22 to E21
R15. Serving from E20 to E19
R16. Serving from E16 to E5
R17. Serving from E15 to E14
R18. Serving from E15 to E13
R19. Serving from E11 to E8
R20. Serving from E11 to E5
R21. Serving from E10 to E8
R22. Serving from E10 to E6
R23. Serving from E7 to E5
R24. Serving from E12 to E6
R25. Serving from E9 to E5
R26. Serving from E17 to E6
R27. Serving from E4 to E6
R28. Serving from E4 to E5
