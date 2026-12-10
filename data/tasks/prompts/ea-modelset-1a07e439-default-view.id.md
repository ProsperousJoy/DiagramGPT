Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 5 hubungan.
Judul: Default View

Elemen:
E1. ApplicationComponent "MainDB"
E2. ApplicationComponent "ArchiveDB"
E3. ApplicationComponent "RPC_DATA" (di dalam E1)
E4. ApplicationComponent "ARCH_DATA" (di dalam E2)
E5. DataObject "ARCH_PROCESS" (di dalam E3)
E6. ApplicationComponent "OWS" (di dalam E1)
E7. ApplicationInterface "ARCH_API" (di dalam E4)
E8. DataObject "ARCH_PROCESS_TABLE" (di dalam E3)
E9. DataObject "DOC" (di dalam E6)
E10. DataObject "PAR_ARCH_TABLES" (di dalam E3)
E11. ApplicationComponent "RPCHSK" (di dalam E1)
E12. DataObject "ARCH_TABLE_OPERATION" (di dalam E3)
E13. DataObject "DOC_XXXXXX" (di dalam E11)
E14. DataObject "ARCH_DOC" (di dalam E4)

Hubungan:
R1. Specialization dari E9 ke E13
R2. Composition dari E5 ke E8
R3. Composition dari E8 ke E12
R4. Composition dari E8 ke E10
R5. Specialization dari E13 ke E14
