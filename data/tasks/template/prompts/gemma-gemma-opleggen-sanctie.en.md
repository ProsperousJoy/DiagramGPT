Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 21 elements and 13 relationships.
Title: Opleggen sanctie

Elements:
E1. BusinessProcess "Bedrijfsproces Opleggen sanctie"
E2. BusinessProcess "Deelproces Voorbereiden Opleggen Sanctie" (inside E1)
E3. BusinessProcess "Deelproces Besluiten" (inside E1)
E4. BusinessProcess "Deelproces Kenbaar maken" (inside E1)
E5. BusinessProcess "Deelproces Registreren en controleren" (inside E2)
E6. BusinessProcess "Deelproces Beoordelen overtreding" (inside E2)
E7. BusinessProcess "Deelproces Uitvoeren hoor & wederhoor" (inside E2)
E8. BusinessProcess "Deelproces Opstellen concept sanctie" (inside E2)
E9. BusinessProcess "Deelproces Besluiten over sanctie" (inside E3)
E10. BusinessProcess "Deelproces Opstellen definitieve sanctie" (inside E3)
E11. BusinessProcess "Deelproces Versturen en registreren sanctie" (inside E4)
E12. BusinessProcess "Deelproces Bepalen vervolgactie" (inside E4)
E13. Container "Procesbouwsteen Beoordeling overtreding"
E14. Container "Procesbouwsteen Gemandateerd besluiten"
E15. BusinessService "Beoordeling overtreding" (inside E13)
E16. BusinessService "Gemandateerde besluitvorming" (inside E14)
E17. BusinessInteraction "Beoordeling door externe partij" (inside E13)
E18. BusinessProcess "Deelproces Gemandateerd besluiten" (inside E14)
E19. BusinessProcess "Processtap Registreren en communiceren" (inside E18)
E20. BusinessProcess "Processtap Agenderen" (inside E18)
E21. BusinessProcess "Processtap Nemen besluit" (inside E18)

Relationships:
R1. Triggering from E5 to E6
R2. Triggering from E6 to E7
R3. Triggering from E7 to E8
R4. Triggering from E8 to E9
R5. Triggering from E9 to E10
R6. Triggering from E10 to E11
R7. Triggering from E11 to E12
R8. Serving from E16 to E9
R9. Realization from E18 to E16
R10. Triggering from E20 to E21
R11. Triggering from E21 to E19
R12. Serving from E15 to E6
R13. Realization from E17 to E15
