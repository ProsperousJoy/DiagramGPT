Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 44 elements and 41 relationships.
Title: 02. Business vrstva

Elements:
E1. BusinessRole "Automobil"
E2. BusinessRole "Řidič"
E3. BusinessRole "Vlastník"
E4. BusinessRole "Autoservis"
E5. BusinessRole "Automobilka"
E6. BusinessRole "Pojišťovna"
E7. BusinessRole "Státní správa"
E8. BusinessRole "Třetí strana"
E9. BusinessObject "Servisní a provozní historie"
E10. BusinessObject "Provozní údaje"
E11. BusinessObject "Pravidelná prohlídka"
E12. AndJunction "Junction"
E13. BusinessObject "Garanční servisní úkon"
E14. Product "Evidence servisní a provozní historie"
E15. BusinessService "Evidence provozních údajů" (inside E14)
E16. BusinessService "Evidence pravidelných prohlídek" (inside E14)
E17. BusinessService "Evidence garančních servisních úkonů" (inside E14)
E18. BusinessService "Evidence nezáručních servisních úkonů" (inside E14)
E19. BusinessService "Evidence pojistných událostí" (inside E14)
E20. BusinessService "Evidence výrobní konfigurace auta" (inside E14)
E21. BusinessService "Evidence protokolů o krádeži auta" (inside E14)
E22. BusinessService "Evidence kontrol STK" (inside E14)
E23. BusinessObject "Nezáruční servisní úkon"
E24. BusinessObject "Výrobní konfigurace auta"
E25. BusinessFunction "Evidování servisní a provozní historie"
E26. BusinessFunction "Zapisování provozních údajů" (inside E25)
E27. BusinessFunction "Zapisování pravidelných prohlídek" (inside E25)
E28. BusinessFunction "Zapisování garančních servisních úkonů" (inside E25)
E29. BusinessFunction "Zapisování nezáručních servisních úkonů" (inside E25)
E30. BusinessFunction "Zapisování pojistných událostí" (inside E25)
E31. BusinessFunction "Zapisování výrobních konfigurací aut" (inside E25)
E32. BusinessFunction "Zapisování protokolů o krádežích aut" (inside E25)
E33. BusinessFunction "Zapisování kontroly STK" (inside E25)
E34. BusinessObject "Pojistná událost"
E35. BusinessObject "Protokol o krádeži auta"
E36. BusinessFunction "Prohlížení provozních údajů" (inside E25)
E37. BusinessFunction "Prohlížení pravidelných prohlídek" (inside E25)
E38. BusinessFunction "Prohlížení garančních servisních úkonů" (inside E25)
E39. BusinessFunction "Prohlížení nezáručních servisních úkonů" (inside E25)
E40. BusinessFunction "Prohlížení pojistných událostí" (inside E25)
E41. BusinessFunction "Prohlížení výrobních konfigurací aut" (inside E25)
E42. BusinessFunction "Prohlížení protokolů o krádežích aut" (inside E25)
E43. BusinessFunction "Prohlížení kontrol STK" (inside E25)
E44. BusinessObject "Kontrola STK"

Relationships:
R1. Aggregation from E9 to E24
R2. Aggregation from E9 to E13
R3. Aggregation from E9 to E10
R4. Aggregation from E9 to E23
R5. Aggregation from E9 to E11
R6. Aggregation from E9 to E34
R7. Aggregation from E9 to E35
R8. Aggregation from E9 to E44
R9. Serving from E22 to E12
R10. Serving from E15 to E12
R11. Serving from E20 to E12
R12. Serving from E18 to E12
R13. Serving from E17 to E12
R14. Serving from E16 to E12
R15. Serving from E21 to E12
R16. Serving from E19 to E12
R17. Access with accessType=Write from E25 to E9
R18. Realization from E27 to E16
R19. Realization from E28 to E17
R20. Realization from E29 to E18
R21. Realization from E30 to E19
R22. Realization from E31 to E20
R23. Realization from E32 to E21
R24. Realization from E33 to E22
R25. Realization from E36 to E15
R26. Realization from E37 to E16
R27. Realization from E38 to E17
R28. Realization from E26 to E15
R29. Realization from E39 to E18
R30. Realization from E40 to E19
R31. Realization from E41 to E20
R32. Realization from E42 to E21
R33. Realization from E43 to E22
R34. Serving from E12 to E1
R35. Serving from E12 to E4
R36. Serving from E12 to E7
R37. Serving from E12 to E3
R38. Serving from E12 to E6
R39. Serving from E12 to E2
R40. Serving from E12 to E8
R41. Serving from E12 to E5
