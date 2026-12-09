Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 29 elements and 25 relationships.
Title: Pharmacy

Elements:
E1. Label "PSA 1: CS Poli Apotheek"
E2. BusinessActor "Patiënt"
E3. BusinessRole "Pharmacist assistent"
E4. BusinessRole "Pharmacist"
E5. BusinessProcess "Process recipe in CGM"
E6. BusinessEvent "Recipe"
E7. BusinessProcess "BSN and COV check insurance data"
E8. BusinessProcess "Provide medication"
E9. BusinessProcess "Medication monitoring"
E10. BusinessObject "Patient file"
E11. CommunicationNetwork "CGM"
E12. CommunicationNetwork "UMC Utrecht LAN"
E13. ApplicationComponent "Brocacef supplier (orders)"
E14. ApplicationFunction "Process recipe" (inside E11)
E15. ApplicationFunction "Monitoring medication" (inside E11)
E16. ApplicationComponent "Central application (Chipsoft HiX)" (inside E12)
E17. ApplicationComponent "National Exchange Point"
E18. ApplicationFunction "BSN Check (Social security number check)" (inside E16)
E19. ApplicationFunction "COV Check" (inside E16)
E20. ApplicationFunction "Patient resgistration" (inside E11)
E21. ApplicationFunction "Medical data" (inside E17)
E22. ApplicationComponent "MIRA (CGM Pharmacy)" (inside E11)
E23. ApplicationFunction "CS Poli-Apotheek" (inside E16)
E24. ApplicationService "SMS/E-mail (track and trace)" (inside E11)
E25. Location "KPN"
E26. DataObject "Patient data" (inside E11)
E27. ApplicationComponent "EZorg" (inside E25)
E28. ApplicationComponent "Autopharma" (inside E11)
E29. ApplicationComponent "ServiLocker" (inside E11)

Relationships:
R1. Serving from E27 to E13
R2. Serving from E17 to E27
R3. Triggering from E2 to E20
R4. Triggering from E2 to E6
R5. Triggering from E6 to E7
R6. Serving from E7 to E18
R7. Access with accessType=Write from E7 to E10
R8. Serving from E7 to E19
R9. Triggering from E7 to E5
R10. Assignment from E3 to E5
R11. Assignment from E3 to E8
R12. Assignment from E3 to E7
R13. Triggering from E5 to E8
R14. Triggering from E8 to E9
R15. Assignment from E4 to E9
R16. Access with accessType=Write from E20 to E26
R17. Realization from E14 to E7
R18. Realization from E26 to E10
R19. Realization from E22 to E15
R20. Realization from E22 to E14
R21. Serving from E22 to E16
R22. Serving from E22 to E27
R23. Realization from E22 to E20
R24. Realization from E28 to E24
R25. Serving from E15 to E9
