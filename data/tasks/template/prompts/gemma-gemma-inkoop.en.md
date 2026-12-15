Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 32 elements and 49 relationships.
Title: Inkoop

Elements:
E1. Grouping "Inkoop"
E2. BusinessObject "Offerte" (inside E1)
E3. BusinessObject "CPV-code" (inside E1)
E4. BusinessObject "Aanbesteding Inhuur" (inside E1)
E5. BusinessObject "Gunning" (inside E1)
E6. BusinessObject "Inschrijving" (inside E1)
E7. BusinessObject "Aanbesteding" (inside E1)
E8. BusinessObject "Aankondiging" (inside E1)
E9. BusinessObject "Uitnodiging" (inside E1)
E10. BusinessObject "Kandidaat" (inside E1)
E11. BusinessObject "Offerteaanvraag" (inside E1)
E12. BusinessObject "Aanvraag Inkooporder" (inside E1)
E13. BusinessObject "Leverancier" (inside E1)
E14. BusinessObject "Contract" (inside E1)
E15. BusinessObject "OrganisatorischeEenheid"
E16. BusinessObject "Leverancier"
E17. BusinessObject "Werkbon"
E18. BusinessObject "Tarief"
E19. BusinessObject "Zaak"
E20. BusinessObject "NatuurlijkPersoon"
E21. BusinessObject "Medewerker"
E22. BusinessObject "Rechtspersoon"
E23. BusinessObject "Uitvoerder Graafwerkzaamheden"
E24. BusinessObject "Aanbesteding Vastgoed"
E25. BusinessObject "Melding"
E26. BusinessObject "Belprovider"
E27. BusinessObject "Product"
E28. BusinessObject "Vervoerder"
E29. BusinessObject "Factuur"
E30. BusinessObject "Server"
E31. BusinessObject "Inkooporder"
E32. BusinessObject "Applicatie"

Relationships:
R1. Association with isDirected=true from E12 to E21 "ingediend bij"
R2. Association with isDirected=true from E12 to E13 "betreft"
R3. Association with isDirected=true from E12 to E15 "afgehandeld door"
R4. Association with isDirected=true from E12 to E31 "mondt uit in"
R5. Association with isDirected=true from E12 to E19 "afhandeling"
R6. Association with isDirected=true from E12 to E14 "betreft"
R7. Association with isDirected=true from E13 to E6 "heeft"
R8. Association with isDirected=true from E13 to E24 "heeft gekwalificeerd"
R9. Specialization from E13 to E22
R10. Association with isDirected=true from E13 to E17 "voert werk uit conform"
R11. Association with isDirected=true from E13 to E10 "biedt aan"
R12. Association with isDirected=true from E13 to E14 "contractant"
R13. Association with isDirected=true from E14 to E18 "bevat"
R14. Association with isDirected=true from E14 to E14 "bovenliggend"
R15. Association with isDirected=true from E7 to E21 "procesleider"
R16. Association with isDirected=true from E7 to E19 "betreft"
R17. Association with isDirected=true from E7 to E5 "mondt uit"
R18. Association with isDirected=true from E5 to E6 "betreft"
R19. Association with isDirected=true from E5 to E10 "betreft"
R20. Association with isDirected=true from E5 to E21 "inhuur"
R21. Association with isDirected=true from E5 to E2 "betreft"
R22. Association with isDirected=true from E8 to E7 "mondt uit"
R23. Association with isDirected=true from E3 to E7 "valt onder"
R24. Association with isDirected=true from E6 to E7 "betreft"
R25. Association with isDirected=true from E2 to E13 "ingediend door"
R26. Association with isDirected=true from E2 to E7 "betreft"
R27. Association with isDirected=true from E11 to E7 "betreft"
R28. Association with isDirected=true from E11 to E13 "gericht aan"
R29. Association with isDirected=true from E9 to E13 "gericht aan"
R30. Association with isDirected=true from E9 to E4 "betreft"
R31. Association with isDirected=true from E4 to E3 "valt onder"
R32. Association with isDirected=true from E4 to E21 "eigenaar"
R33. Association with isDirected=true from E4 to E5 "mondt uit"
R34. Association with isDirected=true from E10 to E20 "betreft"
R35. Association with isDirected=true from E10 to E4 "ingediend voor"
R36. Association with isDirected=true from E21 to E13 "geleverd via"
R37. Association with isDirected=true from E21 to E12 "vraagt aan"
R38. Association with isDirected=true from E31 to E14 "betreft"
R39. Association with isDirected=true from E31 to E13 "verplichting aan"
R40. Association with isDirected=true from E16 to E14 "heeft"
R41. Specialization from E24 to E7
R42. Specialization from E23 to E13
R43. Association with isDirected=true from E25 to E13 "uitvoerder"
R44. Association with isDirected=true from E27 to E13 "leverancier"
R45. Association with isDirected=true from E29 to E13 "crediteur"
R46. Specialization from E26 to E13
R47. Specialization from E28 to E13
R48. Association with isDirected=true from E30 to E13 "heeft leverancier"
R49. Association with isDirected=true from E32 to E13 "heeft leverancier"
