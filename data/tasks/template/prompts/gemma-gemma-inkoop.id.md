Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 32 elemen dan 49 hubungan.
Judul: Inkoop

Elemen:
E1. Grouping "Inkoop"
E2. BusinessObject "Offerte" (di dalam E1)
E3. BusinessObject "CPV-code" (di dalam E1)
E4. BusinessObject "Aanbesteding Inhuur" (di dalam E1)
E5. BusinessObject "Gunning" (di dalam E1)
E6. BusinessObject "Inschrijving" (di dalam E1)
E7. BusinessObject "Aanbesteding" (di dalam E1)
E8. BusinessObject "Aankondiging" (di dalam E1)
E9. BusinessObject "Uitnodiging" (di dalam E1)
E10. BusinessObject "Kandidaat" (di dalam E1)
E11. BusinessObject "Offerteaanvraag" (di dalam E1)
E12. BusinessObject "Aanvraag Inkooporder" (di dalam E1)
E13. BusinessObject "Leverancier" (di dalam E1)
E14. BusinessObject "Contract" (di dalam E1)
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

Hubungan:
R1. Association dengan isDirected=true dari E12 ke E21 "ingediend bij"
R2. Association dengan isDirected=true dari E12 ke E13 "betreft"
R3. Association dengan isDirected=true dari E12 ke E15 "afgehandeld door"
R4. Association dengan isDirected=true dari E12 ke E31 "mondt uit in"
R5. Association dengan isDirected=true dari E12 ke E19 "afhandeling"
R6. Association dengan isDirected=true dari E12 ke E14 "betreft"
R7. Association dengan isDirected=true dari E13 ke E6 "heeft"
R8. Association dengan isDirected=true dari E13 ke E24 "heeft gekwalificeerd"
R9. Specialization dari E13 ke E22
R10. Association dengan isDirected=true dari E13 ke E17 "voert werk uit conform"
R11. Association dengan isDirected=true dari E13 ke E10 "biedt aan"
R12. Association dengan isDirected=true dari E13 ke E14 "contractant"
R13. Association dengan isDirected=true dari E14 ke E18 "bevat"
R14. Association dengan isDirected=true dari E14 ke E14 "bovenliggend"
R15. Association dengan isDirected=true dari E7 ke E21 "procesleider"
R16. Association dengan isDirected=true dari E7 ke E19 "betreft"
R17. Association dengan isDirected=true dari E7 ke E5 "mondt uit"
R18. Association dengan isDirected=true dari E5 ke E6 "betreft"
R19. Association dengan isDirected=true dari E5 ke E10 "betreft"
R20. Association dengan isDirected=true dari E5 ke E21 "inhuur"
R21. Association dengan isDirected=true dari E5 ke E2 "betreft"
R22. Association dengan isDirected=true dari E8 ke E7 "mondt uit"
R23. Association dengan isDirected=true dari E3 ke E7 "valt onder"
R24. Association dengan isDirected=true dari E6 ke E7 "betreft"
R25. Association dengan isDirected=true dari E2 ke E13 "ingediend door"
R26. Association dengan isDirected=true dari E2 ke E7 "betreft"
R27. Association dengan isDirected=true dari E11 ke E7 "betreft"
R28. Association dengan isDirected=true dari E11 ke E13 "gericht aan"
R29. Association dengan isDirected=true dari E9 ke E13 "gericht aan"
R30. Association dengan isDirected=true dari E9 ke E4 "betreft"
R31. Association dengan isDirected=true dari E4 ke E3 "valt onder"
R32. Association dengan isDirected=true dari E4 ke E21 "eigenaar"
R33. Association dengan isDirected=true dari E4 ke E5 "mondt uit"
R34. Association dengan isDirected=true dari E10 ke E20 "betreft"
R35. Association dengan isDirected=true dari E10 ke E4 "ingediend voor"
R36. Association dengan isDirected=true dari E21 ke E13 "geleverd via"
R37. Association dengan isDirected=true dari E21 ke E12 "vraagt aan"
R38. Association dengan isDirected=true dari E31 ke E14 "betreft"
R39. Association dengan isDirected=true dari E31 ke E13 "verplichting aan"
R40. Association dengan isDirected=true dari E16 ke E14 "heeft"
R41. Specialization dari E24 ke E7
R42. Specialization dari E23 ke E13
R43. Association dengan isDirected=true dari E25 ke E13 "uitvoerder"
R44. Association dengan isDirected=true dari E27 ke E13 "leverancier"
R45. Association dengan isDirected=true dari E29 ke E13 "crediteur"
R46. Specialization dari E26 ke E13
R47. Specialization dari E28 ke E13
R48. Association dengan isDirected=true dari E30 ke E13 "heeft leverancier"
R49. Association dengan isDirected=true dari E32 ke E13 "heeft leverancier"
