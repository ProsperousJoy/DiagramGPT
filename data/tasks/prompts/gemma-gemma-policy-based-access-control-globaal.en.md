Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 10 relationships.
Title: Policy Based Access Control globaal

Elements:
E1. ApplicationComponent "Identity Provider"
E2. Label "Authenticatie"
E3. Label "Toegangs controle"
E4. Label "Gebruiker interactie"
E5. Label "Data ontsluiting"
E6. BusinessActor "Gebruiker"
E7. ApplicationComponent "Informatiesysteem A"
E8. ApplicationComponent "API Gateway"
E9. ApplicationComponent "Informatiesysteem B"
E10. ApplicationInterface "API" (inside E9)
E11. ApplicationComponent "Policy Engine"
E12. Label "Autorisatie"

Relationships:
R1. Flow from E6 to E7 "1"
R2. Flow from E7 to E6 "10"
R3. Flow from E7 to E8 "2"
R4. Flow from E9 to E8 "8"
R5. Flow from E8 to E7 "9"
R6. Flow from E8 to E1 "3"
R7. Flow from E8 to E11 "5"
R8. Flow from E8 to E10 "7"
R9. Flow from E11 to E8 "6"
R10. Flow from E1 to E8 "4"
