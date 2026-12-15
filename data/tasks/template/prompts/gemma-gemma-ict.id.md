Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 32 elemen dan 27 hubungan.
Judul: ICT

Elemen:
E1. Grouping "ICT"
E2. BusinessObject "Log" (di dalam E1)
E3. BusinessObject "Toegangsmiddel" (di dalam E1)
E4. BusinessObject "Externe Bron" (di dalam E1)
E5. BusinessObject "Software" (di dalam E1)
E6. BusinessObject "Licentie" (di dalam E1)
E7. BusinessObject "CMDB-item" (di dalam E1)
E8. BusinessObject "Gegeven" (di dalam E1)
E9. BusinessObject "Vervoersmiddel" (di dalam E1)
E10. BusinessObject "Database" (di dalam E1)
E11. BusinessObject "Server" (di dalam E1)
E12. BusinessObject "Linkbaar CMDB-item" (di dalam E1)
E13. BusinessObject "Package" (di dalam E1)
E14. BusinessObject "Leverancier"
E15. BusinessObject "Notitie" (di dalam E1)
E16. BusinessObject "Gebruikerrol" (di dalam E1)
E17. BusinessObject "Versie" (di dalam E1)
E18. BusinessObject "Applicatie" (di dalam E1)
E19. BusinessObject "Medewerker"
E20. BusinessObject "Telefoniegegevens" (di dalam E1)
E21. BusinessObject "Storing" (di dalam E1)
E22. BusinessObject "Aanvraag" (di dalam E1)
E23. BusinessObject "Hardware" (di dalam E1)
E24. BusinessObject "Wijzigingsverzoek" (di dalam E1)
E25. BusinessObject "Inventaris" (di dalam E1)
E26. BusinessObject "Melding" (di dalam E1)
E27. BusinessObject "Nertwerkcomponent" (di dalam E1)
E28. BusinessObject "Domein/Taakveld" (di dalam E1)
E29. BusinessObject "Dienst" (di dalam E1)
E30. BusinessObject "Product" (di dalam E1)
E31. BusinessObject "Document"
E32. BusinessObject "Batch"

Hubungan:
R1. Association dengan isDirected=true dari E4 ke E8 "levert"
R2. Association dengan isDirected=true dari E18 ke E31 "heeft documenten"
R3. Association dengan isDirected=true dari E18 ke E14 "heeft leverancier"
R4. Association dengan isDirected=true dari E18 ke E13 "heeft packages"
R5. Association dengan isDirected=true dari E18 ke E17 "heeft versies"
R6. Association dengan isDirected=true dari E18 ke E19 "rollen"
R7. Specialization dari E18 ke E12
R8. Association dengan isDirected=true dari E18 ke E8 "bevat"
R9. Association dengan isDirected=true dari E18 ke E32 "heeft herkomst"
R10. Association dengan isDirected=true dari E18 ke E15 "heeft notities"
R11. Association dengan isDirected=true dari E11 ke E14 "heeft leverancier"
R12. Specialization dari E11 ke E12
R13. Specialization dari E12 ke E7
R14. Specialization dari E10 ke E12
R15. Association dengan isDirected=true dari E10 ke E11 "server van database"
R16. Association dengan isDirected=true dari E7 ke E2 "heeft changelog"
R17. Specialization dari E3 ke E7
R18. Specialization dari E5 ke E7
R19. Specialization dari E6 ke E7
R20. Specialization dari E9 ke E7
R21. Specialization dari E23 ke E7
R22. Specialization dari E25 ke E7
R23. Specialization dari E27 ke E7
R24. Association dengan isDirected=true dari E15 ke E19 "auteur"
R25. Association dengan isDirected=true dari E29 ke E28 "valt binnen"
R26. Association dengan isDirected=true dari E29 ke E30 "betreft"
R27. Association dengan isDirected=true dari E28 ke E30 "valt binnen"
