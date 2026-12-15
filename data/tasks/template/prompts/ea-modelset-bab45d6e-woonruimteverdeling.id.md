Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 46 elemen dan 54 hubungan.
Judul: Woonruimteverdeling

Elemen:
E1. Grouping "Informatiedomeinmodel Woonruimteverdeling"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (di dalam E2)
E4. DataObject "Cluster" (di dalam E1)
E5. DataObject "Publicatie" (di dalam E1)
E6. DataObject "HuidigeGebruiker" (di dalam E1)
E7. Label "Financiën" (di dalam E2)
E8. Label "Projectontwikkeling" (di dalam E2)
E9. DataObject "Zoekprofiel" (di dalam E1)
E10. Label "Relaties" (di dalam E2)
E11. Label "Overeenkomsten" (di dalam E2)
E12. Label "Vastgoed" (di dalam E2)
E13. Label "Dossier" (di dalam E2)
E14. Label "Onderhoud" (di dalam E2)
E15. DataObject "Eenheid" (di dalam E1)
E16. DataObject "Reactie" (di dalam E1)
E17. DataObject "Relatierol" (di dalam E1)
E18. DataObject "Betaalgegeven" (di dalam E1)
E19. DataObject "Woonsituatie" (di dalam E1)
E20. Label "Woonruimteverdeling" (di dalam E2)
E21. Label "Energie" (di dalam E2)
E22. Label "Kwaliteit" (di dalam E2)
E23. Label "Algemeen" (di dalam E2)
E24. DataObject "Inkomen" (di dalam E1)
E25. DataObject "Relatiegroep" (di dalam E1)
E26. DataObject "Kandidaat" (di dalam E1)
E27. DataObject "Relatie" (di dalam E1)
E28. DataObject "Contactmoment" (di dalam E1)
E29. DataObject "NatuurlijkPersoon" (di dalam E1)
E30. DataObject "Opleiding" (di dalam E1)
E31. DataObject "Signalering" (di dalam E1)
E32. DataObject "Regeling" (di dalam E1)
E33. DataObject "Aanbieding" (di dalam E1)
E34. DataObject "Voorrangsregeling" (di dalam E1)
E35. DataObject "Afspraak" (di dalam E1)
E36. DataObject "Toewijzing" (di dalam E1)
E37. DataObject "Puntenmutatie" (di dalam E1)
E38. DataObject "Puntenberekening" (di dalam E1)
E39. DataObject "VoorrangsregelingProfiel" (di dalam E1)
E40. DataObject "Overeenkomst" (di dalam E1)
E41. DataObject "Puntengebeurtenis" (di dalam E1)
E42. DataObject "Sanctie" (di dalam E1)
E43. DataObject "Inschrijving" (di dalam E1)
E44. DataObject "Huurovereenkomst" (di dalam E1)
E45. DataObject "Serviceovereenkomst" (di dalam E1)
E46. DataObject "Reclamatie" (di dalam E1)

Hubungan:
R1. Association dengan isDirected=true dari E5 ke E15 "eenheden"
R2. Association dengan isDirected=true dari E5 ke E4 "clusters"
R3. Association dengan isDirected=true dari E5 ke E6 "huidigeGebruiker"
R4. Association dengan isDirected=true dari E34 ke E39 "profiel"
R5. Association dengan isDirected=true dari E34 ke E27 "relatie"
R6. Association dengan isDirected=true dari E32 ke E27 "relatie"
R7. Association dengan isDirected=true dari E36 ke E40 "overeenkomst"
R8. Association dengan isDirected=true dari E36 ke E35 "afspraken"
R9. Association dengan isDirected=true dari E36 ke E28 "contactmomenten"
R10. Association dengan isDirected=true dari E36 ke E15 "eenheid"
R11. Association dengan isDirected=true dari E36 ke E26 "kandidaat"
R12. Association dengan isDirected=true dari E36 ke E33 "aanbieding"
R13. Association dengan isDirected=true dari E36 ke E5 "publicatie"
R14. Association dengan isDirected=true dari E36 ke E27 "relatie"
R15. Association dengan isDirected=true dari E33 ke E35 "bezichtiging"
R16. Association dengan isDirected=true dari E33 ke E28 "contactmomenten"
R17. Association dengan isDirected=true dari E33 ke E15 "eenheid"
R18. Association dengan isDirected=true dari E33 ke E26 "kandidaat"
R19. Association dengan isDirected=true dari E33 ke E5 "publicatie"
R20. Association dengan isDirected=true dari E26 ke E28 "contactmomenten"
R21. Association dengan isDirected=true dari E26 ke E15 "eenheid"
R22. Association dengan isDirected=true dari E26 ke E16 "reactie"
R23. Association dengan isDirected=true dari E26 ke E33 "aanbiedingen"
R24. Association dengan isDirected=true dari E26 ke E27 "relatie"
R25. Association dengan isDirected=true dari E16 ke E28 "contactmomenten"
R26. Association dengan isDirected=true dari E16 ke E5 "publicatie"
R27. Association dengan isDirected=true dari E16 ke E27 "relaties"
R28. Association dengan isDirected=true dari E6 ke E27 "relatie"
R29. Association dengan isDirected=true dari E41 ke E40 "inschrijving"
R30. Association dengan isDirected=true dari E42 ke E41 "gebeurtenissen"
R31. Association dengan isDirected=true dari E42 ke E27 "relatie"
R32. Association dengan isDirected=true dari E38 ke E27 "relatie"
R33. Association dengan isDirected=true dari E38 ke E37 "puntenmutaties"
R34. Association dengan isDirected=true dari E37 ke E27 "relatie"
R35. Association dengan isDirected=true dari E37 ke E41 "gebeurtenissen"
R36. Specialization dari E45 ke E40
R37. Specialization dari E44 ke E40
R38. Specialization dari E25 ke E27
R39. Association dengan isDirected=true dari E25 ke E27 "relaties"
R40. Association dengan isDirected=true dari E15 ke E4 "clusters"
R41. Association dengan isDirected=true dari E27 ke E40 "overeenkomsten"
R42. Association dengan isDirected=true dari E27 ke E17 "rollen"
R43. Association dengan isDirected=true dari E27 ke E18 "betaalgegevens"
R44. Association dengan isDirected=true dari E29 ke E34 "voorrangsregelingen"
R45. Association dengan isDirected=true dari E29 ke E32 "regelingen"
R46. Association dengan isDirected=true dari E29 ke E30 "opleidingen"
R47. Specialization dari E29 ke E27
R48. Association dengan isDirected=true dari E29 ke E31 "signaleringen"
R49. Association dengan isDirected=true dari E29 ke E24 "inkomens"
R50. Association dengan isDirected=true dari E29 ke E19 "woonsituatie"
R51. Association dengan isDirected=true dari E46 ke E41 "gebeurtenis"
R52. Association dengan isDirected=true dari E46 ke E27 "relatie"
R53. Specialization dari E43 ke E40
R54. Association dengan isDirected=true dari E9 ke E27 "relatie"
