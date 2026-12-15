Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 22 elements and 20 relationships.
Title: tech-deploy-local

Elements:
E1. BusinessActor "CA-DC"
E2. BusinessActor "MS-SVC"
E3. BusinessActor "Network Management Agency"
E4. BusinessActor "MS-EST"
E5. BusinessActor "CA-DP"
E6. ApplicationComponent "eIDAS Node" (inside E4)
E7. ApplicationComponent "Competent Authority System" (inside E5)
E8. ApplicationComponent "TOOP Connector" (inside E7)
E9. Node "eIDAS Node Server" (inside E4)
E10. ApplicationComponent "Semantic Service" (inside E3)
E11. Node "Competent Authority Server" (inside E5)
E12. Node "Semantic Server" (inside E3)
E13. ApplicationComponent "Participant Directory" (inside E3)
E14. Node "Participant Directory Server" (inside E3)
E15. ApplicationComponent "SMP" (inside E4)
E16. Node "BDXL Server" (inside E3)
E17. Node "SMP Server" (inside E2)
E18. SystemSoftware "BDXL Impl" (inside E3)
E19. ApplicationComponent "BDXL" (inside E3)
E20. Node "DNS Server" (inside E3)
E21. ApplicationComponent "Access Point" (inside E4)
E22. Node "Access Point" (inside E4)

Relationships:
R1. Realization from E14 to E13
R2. Serving from E14 to E11
R3. Serving from E16 to E17
R4. Serving from E20 to E11
R5. Composition from E18 to E16
R6. Composition from E18 to E20
R7. Realization from E18 to E19
R8. Realization from E12 to E10
R9. Serving from E12 to E11
R10. Realization from E9 to E6
R11. Serving from E9 to E9
R12. Realization from E17 to E15
R13. Serving from E17 to E14
R14. Serving from E17 to E11
R15. Realization from E22 to E21
R16. Serving from E22 to E22
R17. Serving from E22 to E11
R18. Serving from E9 to E11
R19. Serving from E22 to E22
R20. Realization from E11 to E7
