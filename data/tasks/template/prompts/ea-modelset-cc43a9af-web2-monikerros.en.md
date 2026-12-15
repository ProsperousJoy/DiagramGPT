Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 19 elements and 21 relationships.
Title: Web2 Monikerros

Elements:
E1. BusinessActor "Loppukäyttäjä"
E2. Product "#3 Järjestelmä"
E3. Container "Monikerrosarkkitehtuuri"
E4. Device "Päätelaite" (inside E3)
E5. Node "Sovelluspalvelin" (inside E3)
E6. Container "MVC Malli" (inside E4)
E7. Path "HTTP(S)" (inside E3)
E8. ApplicationInterface "Palvelurajapinta" (inside E5)
E9. ApplicationCollaboration "Palvelut" (inside E5)
E10. ApplicationInterface "HTML-sivu / Näkymä (View)" (inside E6)
E11. ApplicationComponent "Käsittelijä (Controller)" (inside E6)
E12. DataObject "JSON Sanoma" (inside E7)
E13. DataObject "JSON Malli (Model)" (inside E6)
E14. ApplicationCollaboration "Tiedonhallinta" (inside E5)
E15. DataObject "Luokkamalli" (inside E5)
E16. Node "Tietokantapalvelin" (inside E3)
E17. DataObject "Tietokanta, relaatiomalli" (inside E16)
E18. BusinessObject "Käsitemalli" (inside E3)
E19. Path "TCP/UDP" (inside E3)

Relationships:
R1. Triggering from E1 to E10
R2. Association from E2 to E7
R3. Association from E4 to E7
R4. Access with accessType=Write from E11 to E13
R5. Access with accessType=Write from E11 to E12
R6. Realization from E13 to E18
R7. Access with accessType=Write from E10 to E13
R8. Association from E10 to E11
R9. Realization from E12 to E18
R10. Association from E5 to E7
R11. Association from E5 to E19
R12. Access with accessType=Write from E8 to E12
R13. Serving from E8 to E9
R14. Access with accessType=Write from E8 to E15
R15. Serving from E9 to E14
R16. Access with accessType=Write from E9 to E15
R17. Realization from E15 to E18
R18. Access with accessType=Write from E14 to E15
R19. Access with accessType=Write from E14 to E17
R20. Association from E19 to E16
R21. Realization from E17 to E18
