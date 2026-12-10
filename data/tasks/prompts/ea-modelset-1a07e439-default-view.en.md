Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 5 relationships.
Title: Default View

Elements:
E1. ApplicationComponent "MainDB"
E2. ApplicationComponent "ArchiveDB"
E3. ApplicationComponent "RPC_DATA" (inside E1)
E4. ApplicationComponent "ARCH_DATA" (inside E2)
E5. DataObject "ARCH_PROCESS" (inside E3)
E6. ApplicationComponent "OWS" (inside E1)
E7. ApplicationInterface "ARCH_API" (inside E4)
E8. DataObject "ARCH_PROCESS_TABLE" (inside E3)
E9. DataObject "DOC" (inside E6)
E10. DataObject "PAR_ARCH_TABLES" (inside E3)
E11. ApplicationComponent "RPCHSK" (inside E1)
E12. DataObject "ARCH_TABLE_OPERATION" (inside E3)
E13. DataObject "DOC_XXXXXX" (inside E11)
E14. DataObject "ARCH_DOC" (inside E4)

Relationships:
R1. Specialization from E9 to E13
R2. Composition from E5 to E8
R3. Composition from E8 to E12
R4. Composition from E8 to E10
R5. Specialization from E13 to E14
