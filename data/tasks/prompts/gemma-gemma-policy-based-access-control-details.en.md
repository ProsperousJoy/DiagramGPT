Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 16 elements and 15 relationships.
Title: Policy Based Access Control details

Elements:
E1. ApplicationComponent "Identity Provider"
E2. ApplicationService "Identity service" (inside E1)
E3. ApplicationComponent "Informatiesysteem A"
E4. ApplicationComponent "API Gateway"
E5. ApplicationComponent "Informatiesysteem B"
E6. BusinessActor "Gebruiker"
E7. DataObject "Registratie A"
E8. ApplicationInterface "API" (inside E5)
E9. ApplicationService "Policy Enforcement service" (inside E4)
E10. ApplicationComponent "Policy Engine"
E11. ApplicationService "Policy Access service" (inside E10)
E12. ApplicationService "Policy Decision service" (inside E10)
E13. ApplicationComponent "Informatiesysteem C"
E14. DataObject "Access Policies"
E15. DataObject "Registratie B"
E16. ApplicationService "Policy Information service" (inside E13)

Relationships:
R1. Flow from E6 to E3 "1"
R2. Flow from E3 to E6 "10"
R3. Flow from E3 to E4 "2"
R4. Flow from E5 to E4 "8"
R5. Access with accessType=Read from E5 to E7
R6. Flow from E4 to E3 "9"
R7. Flow from E4 to E1 "3"
R8. Flow from E4 to E10 "5"
R9. Flow from E4 to E8 "7"
R10. Flow from E10 to E4 "6"
R11. Access with accessType=Read from E12 to E14 "B"
R12. Access with accessType=Write from E11 to E14 "A"
R13. Flow from E1 to E4 "4"
R14. Access with accessType=Read from E13 to E15
R15. Flow from E16 to E12 "C"
