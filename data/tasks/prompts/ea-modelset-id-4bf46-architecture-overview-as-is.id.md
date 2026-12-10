Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 10 elemen dan 12 hubungan.
Judul: Architecture Overview: As Is

Elemen:
E1. BusinessActor "Brokers"
E2. BusinessActor "Clients"
E3. Label "6 pages of data that is sent to portal."
E4. Label "Clients fill out portal page and brokers call client back to complete quote."
E5. TechnologyService "Existing Portal"
E6. BusinessActor "Customer Service"
E7. ApplicationFunction "3rd Party Data Sources"
E8. Label "* Policy * Billing * Claims * Distribution * Business Intelligence * CRM * Reinsurance"
E9. ApplicationFunction "AS400"
E10. Label "Need more information about AS400 capabilities, 3rd party data sources and data flow paths."

Hubungan:
R1. Serving dari E1 ke E5
R2. Serving dari E5 ke E9
R3. Serving dari E5 ke E7
R4. Serving dari E2 ke E5
R5. Line dari E9 ke E8
R6. Serving dari E9 ke E7
R7. Serving dari E9 ke E1
R8. Line dari E9 ke E10
R9. Serving dari E6 ke E9
R10. Line dari E7 ke E10
R11. Line dari E3 ke E1
R12. Line dari E4 ke E2
