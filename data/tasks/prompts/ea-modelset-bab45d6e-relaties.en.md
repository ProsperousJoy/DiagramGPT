Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 42 elements and 53 relationships.
Title: Relaties

Elements:
E1. Grouping "Informatiedomeinmodel Relaties"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (inside E2)
E4. Label "Financiën" (inside E2)
E5. DataObject "Telefoonnummer" (inside E1)
E6. DataObject "Relatierol" (inside E1)
E7. DataObject "RelatieAdres" (inside E1)
E8. DataObject "Adres" (inside E1)
E9. DataObject "Signalering" (inside E1)
E10. Label "Projectontwikkeling" (inside E2)
E11. Label "Relaties" (inside E2)
E12. Label "Overeenkomsten" (inside E2)
E13. Label "Vastgoed" (inside E2)
E14. Label "Dossier" (inside E2)
E15. DataObject "Contactgegeven" (inside E1)
E16. Label "Onderhoud" (inside E2)
E17. Label "Woonruimteverdeling" (inside E2)
E18. DataObject "Betaalgegeven" (inside E1)
E19. DataObject "Incassomachtiging" (inside E1)
E20. Label "Energie" (inside E2)
E21. Label "Kwaliteit" (inside E2)
E22. DataObject "Contactmoment" (inside E1)
E23. Label "Algemeen" (inside E2)
E24. DataObject "Woonplaats" (inside E1)
E25. DataObject "Afspraakverzoek" (inside E1)
E26. DataObject "Overeenkomst" (inside E1)
E27. DataObject "Relatie" (inside E1)
E28. DataObject "AfspraakOptie" (inside E1)
E29. DataObject "Account" (inside E1)
E30. DataObject "Inkomen" (inside E1)
E31. DataObject "Afspraak" (inside E1)
E32. DataObject "Woonsituatie" (inside E1)
E33. DataObject "Opleiding" (inside E1)
E34. DataObject "Onderhoudsleverancier" (inside E1)
E35. DataObject "Rechtspersoon" (inside E1)
E36. DataObject "Relatiegroep" (inside E1)
E37. DataObject "NatuurlijkPersoon" (inside E1)
E38. DataObject "Voorrangsregeling" (inside E1)
E39. DataObject "Regeling" (inside E1)
E40. DataObject "Toewijzing" (inside E1)
E41. DataObject "Aanbieding" (inside E1)
E42. DataObject "Reactie" (inside E1)

Relationships:
R1. Association with isDirected=true from E9 to E8 "adres"
R2. Association with isDirected=true from E9 to E27 "relatie"
R3. Association with isDirected=true from E35 to E27 "relaties"
R4. Specialization from E35 to E27
R5. Association with isDirected=true from E15 to E6 "relatierol"
R6. Association with isDirected=true from E15 to E27 "relatie"
R7. Association with isDirected=true from E29 to E26 "abonnementen"
R8. Association with isDirected=true from E29 to E27 "relatie"
R9. Association with isDirected=true from E7 to E8 "adres"
R10. Association with isDirected=true from E7 to E27 "relatie"
R11. Association with isDirected=true from E7 to E6 "relatierol"
R12. Specialization from E5 to E15
R13. Association with isDirected=true from E30 to E27 "relaties"
R14. Association with isDirected=true from E27 to E26 "overeenkomsten"
R15. Association with isDirected=true from E27 to E22 "contactmomenten"
R16. Association with isDirected=true from E27 to E6 "rollen"
R17. Association with isDirected=true from E27 to E36 "groepen"
R18. Association with isDirected=true from E27 to E7 "adressen"
R19. Association with isDirected=true from E27 to E31 "afspraken"
R20. Association with isDirected=true from E27 to E15 "contactgegevens"
R21. Association with isDirected=true from E27 to E18 "betaalgegevens"
R22. Association with isDirected=true from E33 to E27 "relatie"
R23. Specialization from E36 to E27
R24. Association with isDirected=true from E36 to E27 "relaties"
R25. Association with isDirected=true from E18 to E27 "relatie"
R26. Association with isDirected=true from E18 to E19 "incassomachtigingen"
R27. Association with isDirected=true from E18 to E24 "rekeningPlaats"
R28. Association with isDirected=true from E6 to E22 "contactmomenten"
R29. Association with isDirected=true from E6 to E15 "contactgegevens"
R30. Association with isDirected=true from E6 to E27 "rolRelatie"
R31. Association with isDirected=true from E6 to E7 "relatieadressen"
R32. Association with isDirected=true from E6 to E27 "relatie"
R33. Association with isDirected=true from E22 to E27 "relaties"
R34. Association with isDirected=true from E25 to E27 "relaties"
R35. Association with isDirected=true from E25 to E8 "adres"
R36. Association with isDirected=true from E25 to E28 "opties"
R37. Association with isDirected=true from E28 to E27 "relaties"
R38. Association with isDirected=true from E28 to E8 "adres"
R39. Association with isDirected=true from E31 to E8 "adres"
R40. Association with isDirected=true from E31 to E27 "relaties"
R41. Association with isDirected=true from E31 to E15 "contactgegeven"
R42. Association with isDirected=true from E37 to E38 "voorrangsregelingen"
R43. Association with isDirected=true from E37 to E39 "regelingen"
R44. Association with isDirected=true from E37 to E40 "toewijzingen"
R45. Association with isDirected=true from E37 to E41 "aanbiedingen"
R46. Association with isDirected=true from E37 to E33 "opleidingen"
R47. Association with isDirected=true from E37 to E30 "inkomens"
R48. Association with isDirected=true from E37 to E9 "signaleringen"
R49. Association with isDirected=true from E37 to E29 "Account"
R50. Specialization from E37 to E27
R51. Association with isDirected=true from E37 to E32 "woonsituatie"
R52. Specialization from E34 to E35
R53. Association with isDirected=true from E32 to E27 "relatie"
