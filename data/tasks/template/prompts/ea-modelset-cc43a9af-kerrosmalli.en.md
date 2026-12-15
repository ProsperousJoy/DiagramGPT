Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 32 elements and 31 relationships.
Title: Kerrosmalli

Elements:
E1. ApplicationCollaboration "Esityskerros"
E2. ApplicationCollaboration "Vertikaalipalvelut , Cross-cutting, cc"
E3. BusinessActor "Loppukäyttäjä"
E4. ApplicationComponent "Näkymä, view" (inside E1)
E5. DataObject "Malli, model" (inside E1)
E6. DataObject "Domainmalli / JSON Schema" (inside E2)
E7. BusinessObject "Käsitemalli"
E8. ApplicationComponent "OrgUIService" (inside E1)
E9. ApplicationComponent "Kontrolleri, control" (inside E1)
E10. DataObject "InetOrgPerson" (inside E2)
E11. ApplicationComponent "Käyttöliittymän käsittelijät" (inside E1)
E12. BusinessInteraction "Käyttätapaukset"
E13. DataObject "OrgVO" (inside E2)
E14. ApplicationCollaboration "Sovelluskerros"
E15. DataObject "ServiceEvent" (inside E2)
E16. ApplicationInterface "OrgFacade" (inside E14)
E17. ApplicationComponent "Poikkeuksien käsittely" (inside E14)
E18. Product "Palveluväylä, integraatiot"
E19. ApplicationComponent "EventFactory" (inside E2)
E20. ApplicationCollaboration "Liiketoimintakerros"
E21. Product "#3 Osapuolen järjestelmä"
E22. ApplicationComponent "OrgService" (inside E20)
E23. ApplicationComponent "Säännöstön käsittely" (inside E20)
E24. ApplicationComponent "Poikkeukset" (inside E2)
E25. ApplicationCollaboration "Tiedonhallintakerros"
E26. DataObject "Säännöt" (inside E2)
E27. ApplicationInterface "DAO" (inside E25)
E28. DataObject "Resource"
E29. Node "Tietokanta"
E30. ApplicationComponent "DAOProxy" (inside E25)
E31. ApplicationComponent "DAOImpl" (inside E25)
E32. ApplicationInterface "REST"

Relationships:
R1. Serving from E1 to E2
R2. Access with accessType=Write from E4 to E5
R3. Serving from E4 to E9
R4. Access with accessType=Write from E9 to E5
R5. Serving from E9 to E8
R6. Serving from E9 to E11
R7. Access with accessType=Write from E8 to E5
R8. Serving from E8 to E16
R9. Serving from E14 to E2
R10. Serving from E16 to E17
R11. Serving from E16 to E22
R12. Serving from E20 to E2
R13. Serving from E22 to E23
R14. Serving from E22 to E27
R15. Association from E30 to E27
R16. Serving from E30 to E31
R17. Association from E31 to E27
R18. Access with accessType=Write from E31 to E28
R19. Serving from E31 to E32
R20. Association from E3 to E4
R21. Serving from E3 to E12
R22. Association from E21 to E18
R23. Serving from E18 to E14
R24. Realization from E6 to E7
R25. Aggregation from E13 to E10
R26. Aggregation from E13 to E15
R27. Specialization from E10 to E6
R28. Access with accessType=Write from E19 to E15
R29. Association from E12 to E14
R30. Association from E12 to E1
R31. Realization from E29 to E28
