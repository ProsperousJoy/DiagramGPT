Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 42 elemen dan 53 hubungan.
Judul: Relaties

Elemen:
E1. Grouping "Informatiedomeinmodel Relaties"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (di dalam E2)
E4. Label "Financiën" (di dalam E2)
E5. DataObject "Telefoonnummer" (di dalam E1)
E6. DataObject "Relatierol" (di dalam E1)
E7. DataObject "RelatieAdres" (di dalam E1)
E8. DataObject "Adres" (di dalam E1)
E9. DataObject "Signalering" (di dalam E1)
E10. Label "Projectontwikkeling" (di dalam E2)
E11. Label "Relaties" (di dalam E2)
E12. Label "Overeenkomsten" (di dalam E2)
E13. Label "Vastgoed" (di dalam E2)
E14. Label "Dossier" (di dalam E2)
E15. DataObject "Contactgegeven" (di dalam E1)
E16. Label "Onderhoud" (di dalam E2)
E17. Label "Woonruimteverdeling" (di dalam E2)
E18. DataObject "Betaalgegeven" (di dalam E1)
E19. DataObject "Incassomachtiging" (di dalam E1)
E20. Label "Energie" (di dalam E2)
E21. Label "Kwaliteit" (di dalam E2)
E22. DataObject "Contactmoment" (di dalam E1)
E23. Label "Algemeen" (di dalam E2)
E24. DataObject "Woonplaats" (di dalam E1)
E25. DataObject "Afspraakverzoek" (di dalam E1)
E26. DataObject "Overeenkomst" (di dalam E1)
E27. DataObject "Relatie" (di dalam E1)
E28. DataObject "AfspraakOptie" (di dalam E1)
E29. DataObject "Account" (di dalam E1)
E30. DataObject "Inkomen" (di dalam E1)
E31. DataObject "Afspraak" (di dalam E1)
E32. DataObject "Woonsituatie" (di dalam E1)
E33. DataObject "Opleiding" (di dalam E1)
E34. DataObject "Onderhoudsleverancier" (di dalam E1)
E35. DataObject "Rechtspersoon" (di dalam E1)
E36. DataObject "Relatiegroep" (di dalam E1)
E37. DataObject "NatuurlijkPersoon" (di dalam E1)
E38. DataObject "Voorrangsregeling" (di dalam E1)
E39. DataObject "Regeling" (di dalam E1)
E40. DataObject "Toewijzing" (di dalam E1)
E41. DataObject "Aanbieding" (di dalam E1)
E42. DataObject "Reactie" (di dalam E1)

Hubungan:
R1. Association dengan isDirected=true dari E9 ke E8 "adres"
R2. Association dengan isDirected=true dari E9 ke E27 "relatie"
R3. Association dengan isDirected=true dari E35 ke E27 "relaties"
R4. Specialization dari E35 ke E27
R5. Association dengan isDirected=true dari E15 ke E6 "relatierol"
R6. Association dengan isDirected=true dari E15 ke E27 "relatie"
R7. Association dengan isDirected=true dari E29 ke E26 "abonnementen"
R8. Association dengan isDirected=true dari E29 ke E27 "relatie"
R9. Association dengan isDirected=true dari E7 ke E8 "adres"
R10. Association dengan isDirected=true dari E7 ke E27 "relatie"
R11. Association dengan isDirected=true dari E7 ke E6 "relatierol"
R12. Specialization dari E5 ke E15
R13. Association dengan isDirected=true dari E30 ke E27 "relaties"
R14. Association dengan isDirected=true dari E27 ke E26 "overeenkomsten"
R15. Association dengan isDirected=true dari E27 ke E22 "contactmomenten"
R16. Association dengan isDirected=true dari E27 ke E6 "rollen"
R17. Association dengan isDirected=true dari E27 ke E36 "groepen"
R18. Association dengan isDirected=true dari E27 ke E7 "adressen"
R19. Association dengan isDirected=true dari E27 ke E31 "afspraken"
R20. Association dengan isDirected=true dari E27 ke E15 "contactgegevens"
R21. Association dengan isDirected=true dari E27 ke E18 "betaalgegevens"
R22. Association dengan isDirected=true dari E33 ke E27 "relatie"
R23. Specialization dari E36 ke E27
R24. Association dengan isDirected=true dari E36 ke E27 "relaties"
R25. Association dengan isDirected=true dari E18 ke E27 "relatie"
R26. Association dengan isDirected=true dari E18 ke E19 "incassomachtigingen"
R27. Association dengan isDirected=true dari E18 ke E24 "rekeningPlaats"
R28. Association dengan isDirected=true dari E6 ke E22 "contactmomenten"
R29. Association dengan isDirected=true dari E6 ke E15 "contactgegevens"
R30. Association dengan isDirected=true dari E6 ke E27 "rolRelatie"
R31. Association dengan isDirected=true dari E6 ke E7 "relatieadressen"
R32. Association dengan isDirected=true dari E6 ke E27 "relatie"
R33. Association dengan isDirected=true dari E22 ke E27 "relaties"
R34. Association dengan isDirected=true dari E25 ke E27 "relaties"
R35. Association dengan isDirected=true dari E25 ke E8 "adres"
R36. Association dengan isDirected=true dari E25 ke E28 "opties"
R37. Association dengan isDirected=true dari E28 ke E27 "relaties"
R38. Association dengan isDirected=true dari E28 ke E8 "adres"
R39. Association dengan isDirected=true dari E31 ke E8 "adres"
R40. Association dengan isDirected=true dari E31 ke E27 "relaties"
R41. Association dengan isDirected=true dari E31 ke E15 "contactgegeven"
R42. Association dengan isDirected=true dari E37 ke E38 "voorrangsregelingen"
R43. Association dengan isDirected=true dari E37 ke E39 "regelingen"
R44. Association dengan isDirected=true dari E37 ke E40 "toewijzingen"
R45. Association dengan isDirected=true dari E37 ke E41 "aanbiedingen"
R46. Association dengan isDirected=true dari E37 ke E33 "opleidingen"
R47. Association dengan isDirected=true dari E37 ke E30 "inkomens"
R48. Association dengan isDirected=true dari E37 ke E9 "signaleringen"
R49. Association dengan isDirected=true dari E37 ke E29 "Account"
R50. Specialization dari E37 ke E27
R51. Association dengan isDirected=true dari E37 ke E32 "woonsituatie"
R52. Specialization dari E34 ke E35
R53. Association dengan isDirected=true dari E32 ke E27 "relatie"
