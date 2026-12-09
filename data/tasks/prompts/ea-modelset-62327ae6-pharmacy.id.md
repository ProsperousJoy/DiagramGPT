Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 29 elemen dan 25 hubungan.
Judul: Pharmacy

Elemen:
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
E14. ApplicationFunction "Process recipe" (di dalam E11)
E15. ApplicationFunction "Monitoring medication" (di dalam E11)
E16. ApplicationComponent "Central application (Chipsoft HiX)" (di dalam E12)
E17. ApplicationComponent "National Exchange Point"
E18. ApplicationFunction "BSN Check (Social security number check)" (di dalam E16)
E19. ApplicationFunction "COV Check" (di dalam E16)
E20. ApplicationFunction "Patient resgistration" (di dalam E11)
E21. ApplicationFunction "Medical data" (di dalam E17)
E22. ApplicationComponent "MIRA (CGM Pharmacy)" (di dalam E11)
E23. ApplicationFunction "CS Poli-Apotheek" (di dalam E16)
E24. ApplicationService "SMS/E-mail (track and trace)" (di dalam E11)
E25. Location "KPN"
E26. DataObject "Patient data" (di dalam E11)
E27. ApplicationComponent "EZorg" (di dalam E25)
E28. ApplicationComponent "Autopharma" (di dalam E11)
E29. ApplicationComponent "ServiLocker" (di dalam E11)

Hubungan:
R1. Serving dari E27 ke E13
R2. Serving dari E17 ke E27
R3. Triggering dari E2 ke E20
R4. Triggering dari E2 ke E6
R5. Triggering dari E6 ke E7
R6. Serving dari E7 ke E18
R7. Access dengan accessType=Write dari E7 ke E10
R8. Serving dari E7 ke E19
R9. Triggering dari E7 ke E5
R10. Assignment dari E3 ke E5
R11. Assignment dari E3 ke E8
R12. Assignment dari E3 ke E7
R13. Triggering dari E5 ke E8
R14. Triggering dari E8 ke E9
R15. Assignment dari E4 ke E9
R16. Access dengan accessType=Write dari E20 ke E26
R17. Realization dari E14 ke E7
R18. Realization dari E26 ke E10
R19. Realization dari E22 ke E15
R20. Realization dari E22 ke E14
R21. Serving dari E22 ke E16
R22. Serving dari E22 ke E27
R23. Realization dari E22 ke E20
R24. Realization dari E28 ke E24
R25. Serving dari E15 ke E9
