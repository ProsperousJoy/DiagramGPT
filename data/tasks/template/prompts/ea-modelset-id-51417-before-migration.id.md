Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 3 hubungan.
Judul: Before migration

Elemen:
E1. TechnologyService "Ingress"
E2. Container "Legend"
E3. Label "application back-end" (di dalam E2)
E4. ApplicationComponent "legend-purpose-application-component" (di dalam E2)
E5. ApplicationComponent "existing application"
E6. ApplicationService "legend-purpose-application-service" (di dalam E2)
E7. Label "service" (di dalam E2)
E8. ApplicationService "retrieve schema" (di dalam E5)
E9. DataObject "legend-purpose-data-object" (di dalam E2)
E10. Label "data set" (di dalam E2)
E11. DataObject "existing data set"
E12. DataObject "existing schema"
E13. DataObject (tanpa label) (di dalam E2)
E14. Label "schema" (di dalam E2)

Hubungan:
R1. Access dengan accessType=ReadWrite dari E5 ke E11
R2. Access dengan accessType=Read dari E8 ke E12
R3. Flow dari E1 ke E5
