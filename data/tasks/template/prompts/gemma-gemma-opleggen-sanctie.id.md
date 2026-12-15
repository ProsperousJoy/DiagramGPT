Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 21 elemen dan 13 hubungan.
Judul: Opleggen sanctie

Elemen:
E1. BusinessProcess "Bedrijfsproces Opleggen sanctie"
E2. BusinessProcess "Deelproces Voorbereiden Opleggen Sanctie" (di dalam E1)
E3. BusinessProcess "Deelproces Besluiten" (di dalam E1)
E4. BusinessProcess "Deelproces Kenbaar maken" (di dalam E1)
E5. BusinessProcess "Deelproces Registreren en controleren" (di dalam E2)
E6. BusinessProcess "Deelproces Beoordelen overtreding" (di dalam E2)
E7. BusinessProcess "Deelproces Uitvoeren hoor & wederhoor" (di dalam E2)
E8. BusinessProcess "Deelproces Opstellen concept sanctie" (di dalam E2)
E9. BusinessProcess "Deelproces Besluiten over sanctie" (di dalam E3)
E10. BusinessProcess "Deelproces Opstellen definitieve sanctie" (di dalam E3)
E11. BusinessProcess "Deelproces Versturen en registreren sanctie" (di dalam E4)
E12. BusinessProcess "Deelproces Bepalen vervolgactie" (di dalam E4)
E13. Container "Procesbouwsteen Beoordeling overtreding"
E14. Container "Procesbouwsteen Gemandateerd besluiten"
E15. BusinessService "Beoordeling overtreding" (di dalam E13)
E16. BusinessService "Gemandateerde besluitvorming" (di dalam E14)
E17. BusinessInteraction "Beoordeling door externe partij" (di dalam E13)
E18. BusinessProcess "Deelproces Gemandateerd besluiten" (di dalam E14)
E19. BusinessProcess "Processtap Registreren en communiceren" (di dalam E18)
E20. BusinessProcess "Processtap Agenderen" (di dalam E18)
E21. BusinessProcess "Processtap Nemen besluit" (di dalam E18)

Hubungan:
R1. Triggering dari E5 ke E6
R2. Triggering dari E6 ke E7
R3. Triggering dari E7 ke E8
R4. Triggering dari E8 ke E9
R5. Triggering dari E9 ke E10
R6. Triggering dari E10 ke E11
R7. Triggering dari E11 ke E12
R8. Serving dari E16 ke E9
R9. Realization dari E18 ke E16
R10. Triggering dari E20 ke E21
R11. Triggering dari E21 ke E19
R12. Serving dari E15 ke E6
R13. Realization dari E17 ke E15
