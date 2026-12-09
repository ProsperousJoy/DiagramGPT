Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 6 hubungan.
Judul: Salesforce Application Landscape Modelling Pattern - new

Elemen:
E1. Label (tanpa label)
E2. Label (tanpa label)
E3. BusinessFunction "Business Area a"
E4. Location "Market 1"
E5. Capability "Business Capability 1"
E6. Label "Grouping or Properties: 1. Market (already modeled) 2. Org (need new defined, can be treated as "logical location") 3. State (Used Before, Now Active, Plann to Use) 4. Served BA (already Modeled)"
E7. ApplicationComponent "Salesforce Apps in AppExchange"
E8. Capability "Business Capability 2"
E9. Label "AppExchange URL as Element Description (Documentation Field)"

Hubungan:
R1. Realization dari E7 ke E5
R2. Realization dari E7 ke E8
R3. Serving dari E7 ke E4
R4. Line dari E9 ke E7
R5. Line dari E6 ke E7
R6. Aggregation dari E4 ke E3
