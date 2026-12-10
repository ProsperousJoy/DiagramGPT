Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 9 hubungan.
Judul: 03. Aplikační vrstva

Elemen:
E1. ApplicationService "Zapisování provozních záznamů"
E2. ApplicationService "Zapisování servisních záznamů"
E3. ApplicationService "Vyhledávání záznamů"
E4. ApplicationComponent "IoT klient"
E5. ApplicationComponent "Běžný klient"
E6. ApplicationFunction "Zapsání provozního záznamu" (di dalam E4)
E7. ApplicationFunction "Zapsání servisního záznamu" (di dalam E5)
E8. ApplicationFunction "Vyhledání záznamu" (di dalam E5)
E9. ApplicationInterface "API rozhraní"
E10. DataObject "Databáze záznamů"
E11. DataObject "Provozní záznam"
E12. DataObject "Servisní záznam"

Hubungan:
R1. Aggregation dari E10 ke E12
R2. Aggregation dari E10 ke E11
R3. Access dengan accessType=Write dari E4 ke E10
R4. Composition dari E4 ke E9
R5. Realization dari E6 ke E1
R6. Access dengan accessType=Write dari E5 ke E10
R7. Composition dari E5 ke E9
R8. Realization dari E8 ke E3
R9. Realization dari E7 ke E2
