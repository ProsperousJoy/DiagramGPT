Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 32 elemen dan 31 hubungan.
Judul: Kerrosmalli

Elemen:
E1. ApplicationCollaboration "Esityskerros"
E2. ApplicationCollaboration "Vertikaalipalvelut , Cross-cutting, cc"
E3. BusinessActor "Loppukäyttäjä"
E4. ApplicationComponent "Näkymä, view" (di dalam E1)
E5. DataObject "Malli, model" (di dalam E1)
E6. DataObject "Domainmalli / JSON Schema" (di dalam E2)
E7. BusinessObject "Käsitemalli"
E8. ApplicationComponent "OrgUIService" (di dalam E1)
E9. ApplicationComponent "Kontrolleri, control" (di dalam E1)
E10. DataObject "InetOrgPerson" (di dalam E2)
E11. ApplicationComponent "Käyttöliittymän käsittelijät" (di dalam E1)
E12. BusinessInteraction "Käyttätapaukset"
E13. DataObject "OrgVO" (di dalam E2)
E14. ApplicationCollaboration "Sovelluskerros"
E15. DataObject "ServiceEvent" (di dalam E2)
E16. ApplicationInterface "OrgFacade" (di dalam E14)
E17. ApplicationComponent "Poikkeuksien käsittely" (di dalam E14)
E18. Product "Palveluväylä, integraatiot"
E19. ApplicationComponent "EventFactory" (di dalam E2)
E20. ApplicationCollaboration "Liiketoimintakerros"
E21. Product "#3 Osapuolen järjestelmä"
E22. ApplicationComponent "OrgService" (di dalam E20)
E23. ApplicationComponent "Säännöstön käsittely" (di dalam E20)
E24. ApplicationComponent "Poikkeukset" (di dalam E2)
E25. ApplicationCollaboration "Tiedonhallintakerros"
E26. DataObject "Säännöt" (di dalam E2)
E27. ApplicationInterface "DAO" (di dalam E25)
E28. DataObject "Resource"
E29. Node "Tietokanta"
E30. ApplicationComponent "DAOProxy" (di dalam E25)
E31. ApplicationComponent "DAOImpl" (di dalam E25)
E32. ApplicationInterface "REST"

Hubungan:
R1. Serving dari E1 ke E2
R2. Access dengan accessType=Write dari E4 ke E5
R3. Serving dari E4 ke E9
R4. Access dengan accessType=Write dari E9 ke E5
R5. Serving dari E9 ke E8
R6. Serving dari E9 ke E11
R7. Access dengan accessType=Write dari E8 ke E5
R8. Serving dari E8 ke E16
R9. Serving dari E14 ke E2
R10. Serving dari E16 ke E17
R11. Serving dari E16 ke E22
R12. Serving dari E20 ke E2
R13. Serving dari E22 ke E23
R14. Serving dari E22 ke E27
R15. Association dari E30 ke E27
R16. Serving dari E30 ke E31
R17. Association dari E31 ke E27
R18. Access dengan accessType=Write dari E31 ke E28
R19. Serving dari E31 ke E32
R20. Association dari E3 ke E4
R21. Serving dari E3 ke E12
R22. Association dari E21 ke E18
R23. Serving dari E18 ke E14
R24. Realization dari E6 ke E7
R25. Aggregation dari E13 ke E10
R26. Aggregation dari E13 ke E15
R27. Specialization dari E10 ke E6
R28. Access dengan accessType=Write dari E19 ke E15
R29. Association dari E12 ke E14
R30. Association dari E12 ke E1
R31. Realization dari E29 ke E28
