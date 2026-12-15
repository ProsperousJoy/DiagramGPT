Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 23 elements and 18 relationships.
Title: Technology Layer Gap Analysis

Elements:
E1. Plateau "Baseline Technolgy Layer"
E2. Node "Mainframe" (inside E1)
E3. SystemSoftware "Application Server" (inside E2)
E4. SystemSoftware "File Server" (inside E2)
E5. SystemSoftware "DBMS" (inside E2)
E6. WorkPackage "Cloud Implementation Project"
E7. WorkPackage "Decide cloud provider" (inside E6)
E8. WorkPackage "Decide backup appliance" (inside E6)
E9. WorkPackage "Decide security appliance" (inside E6)
E10. Gap "Technology Layer Gap: Baseline - Target"
E11. Deliverable "Commvault" (inside E6)
E12. Deliverable "Cisco ISE" (inside E6)
E13. Deliverable "Amazon EWS" (inside E6)
E14. Plateau "Target Technolgy Layer"
E15. Device "Commvault Backup" (inside E14)
E16. CommunicationNetwork "LAN" (inside E14)
E17. Device "Cisco Identity Service Engine" (inside E14)
E18. Node "Cloud" (inside E14)
E19. Node "DBMS VM" (inside E18)
E20. Node "Application Server VM" (inside E18)
E21. Node "Storage" (inside E18)
E22. Node "File Server VM" (inside E18)
E23. Node "DMS VM" (inside E18)

Relationships:
R1. Realization from E7 to E13
R2. Triggering from E7 to E8
R3. Realization from E13 to E18
R4. Realization from E8 to E11
R5. Triggering from E8 to E9
R6. Realization from E9 to E12
R7. Realization from E11 to E15
R8. Realization from E12 to E17
R9. Association from E10 to E1
R10. Association from E10 to E14
R11. Association from E1 to E6
R12. Association from E3 to E5
R13. Association from E4 to E3
R14. Association from E15 to E18
R15. Association from E15 to E16
R16. Aggregation from E16 to E18
R17. Association from E17 to E16
R18. Association from E17 to E18
