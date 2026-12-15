Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 46 elements and 54 relationships.
Title: Woonruimteverdeling

Elements:
E1. Grouping "Informatiedomeinmodel Woonruimteverdeling"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (inside E2)
E4. DataObject "Cluster" (inside E1)
E5. DataObject "Publicatie" (inside E1)
E6. DataObject "HuidigeGebruiker" (inside E1)
E7. Label "Financiën" (inside E2)
E8. Label "Projectontwikkeling" (inside E2)
E9. DataObject "Zoekprofiel" (inside E1)
E10. Label "Relaties" (inside E2)
E11. Label "Overeenkomsten" (inside E2)
E12. Label "Vastgoed" (inside E2)
E13. Label "Dossier" (inside E2)
E14. Label "Onderhoud" (inside E2)
E15. DataObject "Eenheid" (inside E1)
E16. DataObject "Reactie" (inside E1)
E17. DataObject "Relatierol" (inside E1)
E18. DataObject "Betaalgegeven" (inside E1)
E19. DataObject "Woonsituatie" (inside E1)
E20. Label "Woonruimteverdeling" (inside E2)
E21. Label "Energie" (inside E2)
E22. Label "Kwaliteit" (inside E2)
E23. Label "Algemeen" (inside E2)
E24. DataObject "Inkomen" (inside E1)
E25. DataObject "Relatiegroep" (inside E1)
E26. DataObject "Kandidaat" (inside E1)
E27. DataObject "Relatie" (inside E1)
E28. DataObject "Contactmoment" (inside E1)
E29. DataObject "NatuurlijkPersoon" (inside E1)
E30. DataObject "Opleiding" (inside E1)
E31. DataObject "Signalering" (inside E1)
E32. DataObject "Regeling" (inside E1)
E33. DataObject "Aanbieding" (inside E1)
E34. DataObject "Voorrangsregeling" (inside E1)
E35. DataObject "Afspraak" (inside E1)
E36. DataObject "Toewijzing" (inside E1)
E37. DataObject "Puntenmutatie" (inside E1)
E38. DataObject "Puntenberekening" (inside E1)
E39. DataObject "VoorrangsregelingProfiel" (inside E1)
E40. DataObject "Overeenkomst" (inside E1)
E41. DataObject "Puntengebeurtenis" (inside E1)
E42. DataObject "Sanctie" (inside E1)
E43. DataObject "Inschrijving" (inside E1)
E44. DataObject "Huurovereenkomst" (inside E1)
E45. DataObject "Serviceovereenkomst" (inside E1)
E46. DataObject "Reclamatie" (inside E1)

Relationships:
R1. Association with isDirected=true from E5 to E15 "eenheden"
R2. Association with isDirected=true from E5 to E4 "clusters"
R3. Association with isDirected=true from E5 to E6 "huidigeGebruiker"
R4. Association with isDirected=true from E34 to E39 "profiel"
R5. Association with isDirected=true from E34 to E27 "relatie"
R6. Association with isDirected=true from E32 to E27 "relatie"
R7. Association with isDirected=true from E36 to E40 "overeenkomst"
R8. Association with isDirected=true from E36 to E35 "afspraken"
R9. Association with isDirected=true from E36 to E28 "contactmomenten"
R10. Association with isDirected=true from E36 to E15 "eenheid"
R11. Association with isDirected=true from E36 to E26 "kandidaat"
R12. Association with isDirected=true from E36 to E33 "aanbieding"
R13. Association with isDirected=true from E36 to E5 "publicatie"
R14. Association with isDirected=true from E36 to E27 "relatie"
R15. Association with isDirected=true from E33 to E35 "bezichtiging"
R16. Association with isDirected=true from E33 to E28 "contactmomenten"
R17. Association with isDirected=true from E33 to E15 "eenheid"
R18. Association with isDirected=true from E33 to E26 "kandidaat"
R19. Association with isDirected=true from E33 to E5 "publicatie"
R20. Association with isDirected=true from E26 to E28 "contactmomenten"
R21. Association with isDirected=true from E26 to E15 "eenheid"
R22. Association with isDirected=true from E26 to E16 "reactie"
R23. Association with isDirected=true from E26 to E33 "aanbiedingen"
R24. Association with isDirected=true from E26 to E27 "relatie"
R25. Association with isDirected=true from E16 to E28 "contactmomenten"
R26. Association with isDirected=true from E16 to E5 "publicatie"
R27. Association with isDirected=true from E16 to E27 "relaties"
R28. Association with isDirected=true from E6 to E27 "relatie"
R29. Association with isDirected=true from E41 to E40 "inschrijving"
R30. Association with isDirected=true from E42 to E41 "gebeurtenissen"
R31. Association with isDirected=true from E42 to E27 "relatie"
R32. Association with isDirected=true from E38 to E27 "relatie"
R33. Association with isDirected=true from E38 to E37 "puntenmutaties"
R34. Association with isDirected=true from E37 to E27 "relatie"
R35. Association with isDirected=true from E37 to E41 "gebeurtenissen"
R36. Specialization from E45 to E40
R37. Specialization from E44 to E40
R38. Specialization from E25 to E27
R39. Association with isDirected=true from E25 to E27 "relaties"
R40. Association with isDirected=true from E15 to E4 "clusters"
R41. Association with isDirected=true from E27 to E40 "overeenkomsten"
R42. Association with isDirected=true from E27 to E17 "rollen"
R43. Association with isDirected=true from E27 to E18 "betaalgegevens"
R44. Association with isDirected=true from E29 to E34 "voorrangsregelingen"
R45. Association with isDirected=true from E29 to E32 "regelingen"
R46. Association with isDirected=true from E29 to E30 "opleidingen"
R47. Specialization from E29 to E27
R48. Association with isDirected=true from E29 to E31 "signaleringen"
R49. Association with isDirected=true from E29 to E24 "inkomens"
R50. Association with isDirected=true from E29 to E19 "woonsituatie"
R51. Association with isDirected=true from E46 to E41 "gebeurtenis"
R52. Association with isDirected=true from E46 to E27 "relatie"
R53. Specialization from E43 to E40
R54. Association with isDirected=true from E9 to E27 "relatie"
