Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 13 elemen dan 15 hubungan.
Judul: Default View

Elemen:
E1. ApplicationService "Quotation entry form (Custom PHP)"
E2. ApplicationService "MES Roaster Service"
E3. Container "Microsoft 365 (Cloud Services)"
E4. Container "Custom Integration Layer"
E5. ApplicationService "MS SharePoint Online" (di dalam E3)
E6. ApplicationService "MS Graph API" (di dalam E3)
E7. ApplicationInterface "API Hub (Custom PHP)" (di dalam E4)
E8. ApplicationService "MS Power Apps" (di dalam E3)
E9. ApplicationService "MS Power Automate" (di dalam E3)
E10. ApplicationService "Message Queue (Azure Queue Storage)" (di dalam E4)
E11. DataObject "Message" (di dalam E4)
E12. ApplicationService "MS Planner" (di dalam E3)
E13. TechnologyService "Camunda: Workflow/Process Control"

Hubungan:
R1. Access dengan accessType=ReadWrite dari E13 ke E11
R2. Triggering dari E13 ke E7
R3. Flow dari E1 ke E6
R4. Serving dari E9 ke E5
R5. Serving dari E6 ke E5
R6. Serving dari E5 ke E8
R7. Triggering dari E8 ke E12
R8. Triggering dari E10 ke E7
R9. Triggering dari E10 ke E13
R10. Access dengan accessType=ReadWrite dari E10 ke E11
R11. Triggering dari E10 ke E9
R12. Access dengan accessType=ReadWrite dari E7 ke E11
R13. Association dari E7 ke E2
R14. Association dari E7 ke E1
R15. Association dari E7 ke E6
