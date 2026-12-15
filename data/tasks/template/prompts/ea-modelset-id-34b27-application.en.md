Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 16 elements and 8 relationships.
Title: Application

Elements:
E1. BusinessActor "Everyone"
E2. ApplicationComponent "M.I.S.T.R.A."
E3. Node "back-up server"
E4. ApplicationComponent "Zoo Web" (inside E3)
E5. Node "raspberry pi 4"
E6. ApplicationComponent "Zoo Museum" (inside E3)
E7. ApplicationComponent "Landing Page" (inside E4)
E8. ApplicationComponent "Malibu Point Home Assistant" (inside E5)
E9. ApplicationComponent "Personal Website" (inside E4)
E10. BusinessActor "MEEEEEE"
E11. ApplicationComponent "Glances Client" (inside E5)
E12. ApplicationComponent "Database" (inside E5)
E13. ApplicationComponent "UFW" (inside E14)
E14. Node "file server"
E15. Artifact "Firewall configuration" (inside E3)
E16. ApplicationComponent "file store" (inside E14)

Relationships:
R1. Triggering from E2 to E6
R2. Triggering from E2 to E8
R3. Association from E13 to E15
R4. Triggering from E8 to E6
R5. Triggering from E8 to E11
R6. Serving from E8 to E12
R7. Triggering from E10 to E8
R8. Triggering from E1 to E4
