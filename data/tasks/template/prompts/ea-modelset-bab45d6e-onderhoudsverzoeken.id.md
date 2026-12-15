Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 27 elemen dan 17 hubungan.
Judul: Onderhoudsverzoeken

Elemen:
E1. DataObject "OHD: Onderhoudsverzoeken"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (di dalam E2)
E4. DataObject "Onderhoudsverzoek" (di dalam E1)
E5. DataObject "Relatie" (di dalam E1)
E6. Label "Financiën" (di dalam E2)
E7. DataObject "NatuurlijkPersoon" (di dalam E1)
E8. Label "Projectontwikkeling" (di dalam E2)
E9. Label "Relaties" (di dalam E2)
E10. Label "Overeenkomsten" (di dalam E2)
E11. Label "Vastgoed" (di dalam E2)
E12. DataObject "Relatierol" (di dalam E1)
E13. Label "Dossier" (di dalam E2)
E14. Label "Onderhoud" (di dalam E2)
E15. Label "Woonruimteverdeling" (di dalam E2)
E16. DataObject "Onderhoudstaak" (di dalam E1)
E17. DataObject "Afspraak" (di dalam E1)
E18. DataObject "Defect" (di dalam E1)
E19. DataObject "Contactmoment" (di dalam E1)
E20. DataObject "Contactgegeven" (di dalam E1)
E21. Label "Energie" (di dalam E2)
E22. Label "Kwaliteit" (di dalam E2)
E23. Label "Algemeen" (di dalam E2)
E24. DataObject "Telefoonnummer" (di dalam E1)
E25. DataObject "Onderhoudsbesteding" (di dalam E1)
E26. DataObject "Onderhoudstaakvoorcalculatie" (di dalam E1)
E27. DataObject "Standaardprijs" (di dalam E1)

Hubungan:
R1. Association dengan isDirected=true dari E4 ke E18 "defecten"
R2. Association dengan isDirected=true dari E4 ke E19 "contactmomenten"
R3. Association dengan isDirected=true dari E4 ke E17 "voorkeursafspraken"
R4. Association dengan isDirected=true dari E4 ke E5 "relaties"
R5. Association dengan isDirected=true dari E4 ke E16 "onderhoudstaken"
R6. Association dengan isDirected=true dari E18 ke E5 "relaties"
R7. Association dengan isDirected=true dari E17 ke E5 "relaties"
R8. Association dengan isDirected=true dari E5 ke E20 "contactgegevens"
R9. Association dengan isDirected=true dari E5 ke E12 "rollen"
R10. Association dengan isDirected=true dari E16 ke E5 "relaties"
R11. Association dengan isDirected=true dari E16 ke E25 "onderhoudsbestedingen"
R12. Association dengan isDirected=true dari E16 ke E17 "afspraken"
R13. Association dengan isDirected=true dari E16 ke E26 "voorcalculaties"
R14. Association dengan isDirected=true dari E26 ke E27 "Standaardprijs"
R15. Specialization dari E24 ke E20
R16. Association dengan isDirected=true dari E19 ke E5 "relaties"
R17. Specialization dari E7 ke E5
