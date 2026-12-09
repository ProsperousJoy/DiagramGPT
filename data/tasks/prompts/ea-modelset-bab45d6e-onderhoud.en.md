Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 34 elements and 41 relationships.
Title: Onderhoud

Elements:
E1. Grouping "Informatiedomeinmodel Onderhoud"
E2. Grouping "Legenda informatiedomeinen"
E3. DataObject "Contactmoment" (inside E1)
E4. Label "Organisatie" (inside E2)
E5. Label "Financiën" (inside E2)
E6. Label "Projectontwikkeling" (inside E2)
E7. DataObject "Eenheid" (inside E1)
E8. Label "Relaties" (inside E2)
E9. Label "Overeenkomsten" (inside E2)
E10. DataObject "Defect" (inside E1)
E11. DataObject "Onderhoudsverzoek" (inside E1)
E12. Label "Vastgoed" (inside E2)
E13. Label "Dossier" (inside E2)
E14. DataObject "Cluster" (inside E1)
E15. Label "Onderhoud" (inside E2)
E16. Label "Woonruimteverdeling" (inside E2)
E17. Label "Energie" (inside E2)
E18. DataObject "Onderhoudsverzoekverrekening" (inside E1)
E19. Label "Kwaliteit" (inside E2)
E20. DataObject "CollectiefObject" (inside E1)
E21. Label "Algemeen" (inside E2)
E22. DataObject "Afspraak" (inside E1)
E23. DataObject "Onderhoudsorder" (inside E1)
E24. DataObject "Inspectierapport" (inside E1)
E25. DataObject "BouwkundigElement" (inside E1)
E26. DataObject "Onderhoudsovereenkomst" (inside E1)
E27. DataObject "Onderhoudstaak" (inside E1)
E28. DataObject "Onderhoudstaakvoorcalculatie" (inside E1)
E29. DataObject "Offerte" (inside E1)
E30. DataObject "Standaardprijs" (inside E1)
E31. DataObject "Onderhoudsbesteding" (inside E1)
E32. DataObject "Debiteur" (inside E1)
E33. DataObject "Relatie" (inside E1)
E34. DataObject "Relatierol" (inside E1)

Relationships:
R1. Association with isDirected=true from E24 to E23 "inpectieOrder"
R2. Association with isDirected=true from E24 to E10 "geconstateerdeDefecten"
R3. Association with isDirected=true from E24 to E33 "relaties"
R4. Association with isDirected=true from E24 to E27 "voorgesteldeOnderhoudstaken"
R5. Association with isDirected=true from E11 to E33 "relaties"
R6. Association with isDirected=true from E11 to E23 "onderhoudsorders"
R7. Association with isDirected=true from E11 to E11 "gerelateerdeOnderhoudsverzoeken"
R8. Association with isDirected=true from E11 to E22 "voorkeursafspraken"
R9. Association with isDirected=true from E11 to E3 "contactmomenten"
R10. Association with isDirected=true from E11 to E10 "defecten"
R11. Association with isDirected=true from E11 to E18 "verrekeningen"
R12. Association with isDirected=true from E31 to E27 "onderhoudstaak"
R13. Association with isDirected=true from E23 to E33 "relaties"
R14. Association with isDirected=true from E23 to E10 "defecten"
R15. Association with isDirected=true from E23 to E27 "onderhoudstaken"
R16. Association with isDirected=true from E23 to E11 "onderhoudsverzoeken"
R17. Association with isDirected=true from E23 to E22 "afspraken"
R18. Association with isDirected=true from E23 to E26 "overeenkomst"
R19. Association with isDirected=true from E23 to E29 "offertes"
R20. Association with isDirected=true from E23 to E23 "bovenliggendeOrder"
R21. Association with isDirected=true from E23 to E32 "debiteur"
R22. Association with isDirected=true from E28 to E27 "onderhoudstaak"
R23. Association with isDirected=true from E28 to E30 "Standaardprijs"
R24. Association with isDirected=true from E27 to E31 "onderhoudsbestedingen"
R25. Association with isDirected=true from E27 to E33 "relaties"
R26. Association with isDirected=true from E27 to E11 "onderhoudsverzoek"
R27. Association with isDirected=true from E27 to E28 "voorcalculaties"
R28. Association with isDirected=true from E27 to E22 "afspraken"
R29. Association with isDirected=true from E27 to E23 "onderhoudsorder"
R30. Association with isDirected=true from E10 to E33 "relaties"
R31. Association with isDirected=true from E10 to E7 "eenheid"
R32. Association with isDirected=true from E10 to E14 "cluster"
R33. Association with isDirected=true from E10 to E25 "bouwkundigElement"
R34. Association with isDirected=true from E10 to E11 "onderhoudsverzoeken"
R35. Association with isDirected=true from E10 to E24 "inspectierapport"
R36. Association with isDirected=true from E10 to E20 "collectiefObject"
R37. Association with isDirected=true from E30 to E28 "onderhoudstaakVoorcalculaties"
R38. Association with isDirected=true from E32 to E33 "relatie"
R39. Association with isDirected=true from E33 to E34 "rollen"
R40. Association with isDirected=true from E33 to E11 "onderhoudsverzoeken"
R41. Association with isDirected=true from E18 to E23 "order"
