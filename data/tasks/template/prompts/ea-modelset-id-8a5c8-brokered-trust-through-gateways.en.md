Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 17 elements and 19 relationships.
Title: Brokered trust through gateways

Elements:
E1. BusinessRole "Data Consumer"
E2. ApplicationComponent "Data Consumer System"
E3. DataObject "TOOP Data Request"
E4. ApplicationComponent "Data Provider System"
E5. BusinessRole "Data Provider"
E6. ApplicationProcess "Deliver message"
E7. BusinessRole "Access Point Provider (DP)"
E8. BusinessRole "Access Point Provider (DC)"
E9. ApplicationProcess "Send message"
E10. ApplicationProcess "Verify Data Provider" (inside E6)
E11. ApplicationProcess "Verify Data Consumer" (inside E9)
E12. ApplicationComponent "TOOP eDelivery Access Point (DC)"
E13. DataObject "AS4 Message"
E14. ApplicationComponent "TOOP eDelivery Access Point (DP)"
E15. ApplicationProcess "Seal the AS4 message"
E16. DataObject "Access Point Provider's Certificate"
E17. ApplicationProcess "Verify the seal of the AS4 message"

Relationships:
R1. Serving from E2 to E1
R2. Access with accessType=Write from E2 to E3
R3. Serving from E4 to E5
R4. Access with accessType=Read from E4 to E3
R5. Association from E8 to E16 "has been issued a"
R6. Assignment from E12 to E9
R7. Assignment from E12 to E15
R8. Access with accessType=Write from E12 to E13
R9. Serving from E12 to E8
R10. Aggregation from E13 to E3
R11. Serving from E9 to E2
R12. Association from E16 to E13 "sealed using"
R13. Access with accessType=Read from E15 to E16
R14. Assignment from E14 to E17
R15. Serving from E14 to E7
R16. Access with accessType=Read from E14 to E13
R17. Assignment from E14 to E6
R18. Access with accessType=Read from E17 to E16
R19. Serving from E6 to E4
