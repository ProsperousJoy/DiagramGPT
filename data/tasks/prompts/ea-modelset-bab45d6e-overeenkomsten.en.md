Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 42 elements and 36 relationships.
Title: Overeenkomsten

Elements:
E1. Grouping "Informatiedomeinmodel Overeenkomsten"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (inside E2)
E4. DataObject "Contactmoment" (inside E1)
E5. DataObject "Betaalwijze" (inside E1)
E6. Label "Financiën" (inside E2)
E7. Label "Projectontwikkeling" (inside E2)
E8. Label "Relaties" (inside E2)
E9. DataObject "Relatie" (inside E1)
E10. DataObject "Relatierol" (inside E1)
E11. DataObject "Prijscomponent" (inside E1)
E12. Label "Overeenkomsten" (inside E2)
E13. DataObject "Overeenkomstkoppeling" (inside E1)
E14. Label "Vastgoed" (inside E2)
E15. Label "Dossier" (inside E2)
E16. Label "Onderhoud" (inside E2)
E17. Label "Woonruimteverdeling" (inside E2)
E18. Label "Energie" (inside E2)
E19. DataObject "RelatieAdres" (inside E1)
E20. Label "Kwaliteit" (inside E2)
E21. DataObject "Overeenkomst" (inside E1)
E22. Label "Algemeen" (inside E2)
E23. DataObject "Garantie" (inside E1)
E24. DataObject "Afspraak" (inside E1)
E25. DataObject "Huuropzegging" (inside E1)
E26. DataObject "Eenheid" (inside E1)
E27. DataObject "Onderhoudsverzoek" (inside E1)
E28. DataObject "Huurovereenkomst" (inside E1)
E29. DataObject "Koopovereenkomst" (inside E1)
E30. DataObject "Serviceovereenkomst" (inside E1)
E31. DataObject "Onderhoudsovereenkomst" (inside E1)
E32. DataObject "Arbeidsovereenkomst" (inside E1)
E33. DataObject "Inschrijving" (inside E1)
E34. DataObject "Huurgeschil" (inside E1)
E35. DataObject "HuurgeschilActie" (inside E1)
E36. DataObject "HuurgeschilUitspraak" (inside E1)
E37. DataObject "Huurtoeslag" (inside E1)
E38. DataObject "Onderverhuur" (inside E1)
E39. DataObject "Onderhoudsorder" (inside E1)
E40. DataObject "Cluster" (inside E1)
E41. DataObject "CollectiefObject" (inside E1)
E42. DataObject "BouwkundigElement" (inside E1)

Relationships:
R1. Association with isDirected=true from E35 to E34 "huurgeschil"
R2. Association with isDirected=true from E34 to E4 "contactmomenten"
R3. Association with isDirected=true from E34 to E9 "relatie"
R4. Association with isDirected=true from E34 to E28 "huurovereenkomst"
R5. Association with isDirected=true from E34 to E36 "uitspraken"
R6. Association with isDirected=true from E34 to E35 "acties"
R7. Association with isDirected=true from E31 to E42 "bouwkundigElement"
R8. Association with isDirected=true from E31 to E39 "orders"
R9. Association with isDirected=true from E31 to E41 "collectiefObject"
R10. Association with isDirected=true from E31 to E40 "cluster"
R11. Specialization from E31 to E21
R12. Association with isDirected=true from E36 to E34 "huurgeschil"
R13. Specialization from E30 to E21
R14. Specialization from E29 to E21
R15. Association with isDirected=true from E21 to E4 "contactmomenten"
R16. Association with isDirected=true from E21 to E23 "garanties"
R17. Association with isDirected=true from E21 to E26 "eenheden"
R18. Association with isDirected=true from E21 to E11 "prijscomponenten"
R19. Association with isDirected=true from E21 to E27 "onderhoudsverzoeken"
R20. Association with isDirected=true from E21 to E9 "relaties"
R21. Association with isDirected=true from E21 to E5 "betaalwijzen"
R22. Association with isDirected=true from E21 to E21 "bovenliggendeOvereenkomst"
R23. Association with isDirected=true from E28 to E37 "huurtoeslagen"
R24. Association with isDirected=true from E28 to E34 "huurgeschillen"
R25. Specialization from E28 to E21
R26. Association with isDirected=true from E28 to E38 "onderverhuren"
R27. Association with isDirected=true from E25 to E9 "relaties"
R28. Association with isDirected=true from E25 to E21 "overeenkomst"
R29. Association with isDirected=true from E25 to E19 "nieuweAdressen"
R30. Association with isDirected=true from E25 to E24 "inspectieafspraken"
R31. Association with isDirected=true from E25 to E27 "onderhoudsverzoek"
R32. Association with isDirected=true from E9 to E21 "overeenkomsten"
R33. Association with isDirected=true from E9 to E10 "rollen"
R34. Association with isDirected=true from E13 to E21 "overeenkomsten"
R35. Specialization from E32 to E21
R36. Specialization from E33 to E21
