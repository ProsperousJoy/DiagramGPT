Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 25 elements and 11 relationships.
Title: TB05 Target Service Delivery Structure

Elements:
E1. Location "Client Locations Nationwide"
E2. Location "ArchiServices London Office"
E3. BusinessActor "Service Management" (inside E2)
E4. BusinessFunction "Mobile Engineering" (inside E1)
E5. BusinessActor "Customer Services" (inside E2)
E6. BusinessActor "Application Services" (inside E2)
E7. BusinessFunction "Service Desk" (inside E5)
E8. BusinessFunction "Customer Support" (inside E5)
E9. BusinessFunction "Application Support" (inside E6)
E10. Device "Local Client Infrastructure" (inside E1)
E11. Path "Service Support WAN"
E12. Path "Backup WAN"
E13. ApplicationComponent "Local Client Applications" (inside E10)
E14. Device "Local Client Devices" (inside E1)
E15. Location "ArchiServices Stevenage Data Center"
E16. Location "Disaster Recovery Warrington"
E17. BusinessActor "Infrastructure Services" (inside E15)
E18. Device "ArchiServices Infrastructure" (inside E15)
E19. Node "Backup System" (inside E16)
E20. BusinessFunction "Remote Infrastructure Support" (inside E17)
E21. ApplicationComponent "Service Desk Application" (inside E18)
E22. Path "Client WAN"
E23. Device "Client Infrastructure" (inside E15)
E24. ApplicationComponent "Client Applications" (inside E23)
E25. ApplicationComponent "Monitoring System" (inside E18)

Relationships:
R1. Association from E4 to E14
R2. Association from E4 to E10
R3. Association from E2 to E12
R4. Association from E2 to E11
R5. Association from E12 to E16
R6. Association from E12 to E11
R7. Association from E11 to E15
R8. Association from E15 to E22
R9. Association from E25 to E24
R10. Association from E21 to E25
R11. Association from E22 to E1
