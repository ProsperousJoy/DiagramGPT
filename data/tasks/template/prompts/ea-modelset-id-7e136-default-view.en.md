Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 25 elements and 25 relationships.
Title: Default View

Elements:
E1. ApplicationComponent "e-Biz Client"
E2. ApplicationComponent "e-Biz Server"
E3. ApplicationComponent "Business Rules"
E4. Artifact "e-Biz Client Application (Artificat)"
E5. Artifact "e-Biz Server (Artifact)"
E6. TechnologyService "DB2 (Technology Service)"
E7. Artifact "Business Rules (Artificat)"
E8. Node "Windows Client"
E9. Node "[svr001] e-Biz Server"
E10. Node "[MF]"
E11. Node "[svr002] ILOG Server"
E12. SystemSoftware "Windows (System Software)" (inside E8)
E13. SystemSoftware "[svr001] IIS Web Server (System Software)" (inside E9)
E14. SystemSoftware "[MF] DB2 (System Software))" (inside E10)
E15. SystemSoftware "[svr002] ILOG (System Software)" (inside E11)
E16. SystemSoftware "[svr001] Windows Server (System Software)" (inside E9)
E17. SystemSoftware "[svr002] Windows Server (System Software)" (inside E11)
E18. Device "Desktop PC (Device)" (inside E8)
E19. Device "[svr001] x86 (Device)" (inside E9)
E20. SystemSoftware "[MF] z/OS (System Software)" (inside E10)
E21. Device "[MF] (Device)" (inside E10)
E22. Device "[svr002] x86 (Device)" (inside E11)
E23. Label "The branches are connected through a mix of lines with different capacities (SDSL, Fiber, etc.)"
E24. CommunicationNetwork "Branches WAN"
E25. CommunicationNetwork "Datacenter LAN"

Relationships:
R1. Serving from E2 to E1
R2. Serving from E3 to E2
R3. Association from E9 to E25
R4. Assignment from E9 to E5
R5. Serving from E16 to E13
R6. Assignment from E19 to E13
R7. Assignment from E19 to E16
R8. Association from E10 to E25
R9. Realization from E10 to E6
R10. Serving from E20 to E14
R11. Assignment from E21 to E14
R12. Assignment from E21 to E20
R13. Assignment from E8 to E4
R14. Assignment from E18 to E12
R15. Association from E11 to E25
R16. Assignment from E11 to E7
R17. Assignment from E22 to E15
R18. Assignment from E22 to E17
R19. Serving from E17 to E15
R20. Association from E24 to E8
R21. Association from E24 to E25
R22. Realization from E4 to E1
R23. Realization from E5 to E2
R24. Serving from E6 to E2
R25. Realization from E7 to E3
