Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 29 elemen dan 18 hubungan.
Judul: Onderhoudsorders

Elemen:
E1. DataObject "OHD: Onderhoudsorders"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (di dalam E2)
E4. Label "Financiën" (di dalam E2)
E5. DataObject "Defect" (di dalam E1)
E6. DataObject "Onderhoudsorder" (di dalam E1)
E7. DataObject "Afspraak" (di dalam E1)
E8. DataObject "Adres" (di dalam E1)
E9. Label "Projectontwikkeling" (di dalam E2)
E10. Label "Relaties" (di dalam E2)
E11. Label "Overeenkomsten" (di dalam E2)
E12. Label "Vastgoed" (di dalam E2)
E13. Label "Dossier" (di dalam E2)
E14. DataObject "Relatierol" (di dalam E1)
E15. DataObject "Relatie" (di dalam E1)
E16. DataObject "Eenheidadres" (di dalam E1)
E17. Label "Onderhoud" (di dalam E2)
E18. Label "Woonruimteverdeling" (di dalam E2)
E19. Label "Energie" (di dalam E2)
E20. Label "Kwaliteit" (di dalam E2)
E21. DataObject "Contactgegeven" (di dalam E1)
E22. DataObject "NatuurlijkPersoon" (di dalam E1)
E23. DataObject "Onderhoudstaak" (di dalam E1)
E24. DataObject "Onderhoudstaakvoorcalculatie" (di dalam E1)
E25. DataObject "Woonplaats" (di dalam E1)
E26. Label "Algemeen" (di dalam E2)
E27. DataObject "Telefoonnummer" (di dalam E1)
E28. DataObject "Onderhoudsbesteding" (di dalam E1)
E29. DataObject "Standaardprijs" (di dalam E1)

Hubungan:
R1. Association dengan isDirected=true dari E6 ke E5 "defecten"
R2. Association dengan isDirected=true dari E6 ke E23 "onderhoudstaken"
R3. Association dengan isDirected=true dari E6 ke E7 "afspraken"
R4. Association dengan isDirected=true dari E6 ke E15 "relaties"
R5. Association dengan isDirected=true dari E5 ke E15 "relaties"
R6. Association dengan isDirected=true dari E15 ke E21 "contactgegevens"
R7. Association dengan isDirected=true dari E15 ke E14 "rollen"
R8. Association dengan isDirected=true dari E23 ke E24 "voorcalculaties"
R9. Association dengan isDirected=true dari E23 ke E7 "afspraken"
R10. Association dengan isDirected=true dari E23 ke E15 "relaties"
R11. Association dengan isDirected=true dari E23 ke E28 "onderhoudsbestedingen"
R12. Association dengan isDirected=true dari E24 ke E29 "Standaardprijs"
R13. Association dengan isDirected=true dari E7 ke E8 "adres"
R14. Association dengan isDirected=true dari E7 ke E15 "relaties"
R15. Specialization dari E22 ke E15
R16. Specialization dari E27 ke E21
R17. Specialization dari E16 ke E8
R18. Association dengan isDirected=true dari E16 ke E25 "woonplaats"
