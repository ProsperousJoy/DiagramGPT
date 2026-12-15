Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 23 elements and 10 relationships.
Title: AS03 Service Delivery Structure

Elements:
E1. Location "Client Locations Nationwide"
E2. Location "ArchiServices London Office"
E3. BusinessFunction "Mobile Engineering" (inside E1)
E4. BusinessActor "Service Management" (inside E2)
E5. BusinessActor "Customer Services" (inside E2)
E6. BusinessActor "Application Services" (inside E2)
E7. BusinessFunction "Customer Support" (inside E5)
E8. BusinessFunction "Application Support" (inside E6)
E9. Device "Local Client Infrastructure" (inside E1)
E10. Path "Service Support WAN"
E11. Path "Backup WAN"
E12. ApplicationComponent "Local Client Applications" (inside E9)
E13. Device "Local Client Devices" (inside E1)
E14. Location "ArchiServices Stevenage Data Center"
E15. Location "Disaster Recovery Warrington"
E16. BusinessActor "Infrastructure Services" (inside E14)
E17. Node "Backup System" (inside E15)
E18. BusinessFunction "Remote Infrastructure Support" (inside E16)
E19. Path "Client WAN"
E20. Device "Client Infrastructure" (inside E14)
E21. Device "ArchiServices Infrastructure" (inside E14)
E22. ApplicationComponent "Client Applications" (inside E20)
E23. ApplicationComponent "Monitoring System" (inside E21)

Relationships:
R1. Association from E3 to E9
R2. Association from E3 to E13
R3. Association from E2 to E10
R4. Association from E2 to E11
R5. Association from E11 to E15
R6. Association from E11 to E10
R7. Association from E10 to E14
R8. Association from E14 to E19
R9. Association from E23 to E22
R10. Association from E19 to E1
