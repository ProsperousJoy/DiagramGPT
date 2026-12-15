Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 13 elemen dan 13 hubungan.
Judul: Database

Elemen:
E1. BusinessActor "User"
E2. Artifact "WS<sys.Profile>"
E3. Artifact "CDoc<sys.LinkedWorkspace>"
E4. BusinessObject "Workspace"
E5. Artifact "WS<Workspace>"
E6. BusinessObject "Channel"
E7. BusinessObject "Direct Messages"
E8. Artifact "WS<Channel>"
E9. Artifact "CDoc<WorkspaceChannel>"
E10. Artifact "WDoc<Message>"
E11. Artifact "WDoc<Reply>"
E12. Label "-N10n. Unread channels"
E13. Label "Aggregate: Кластер связанных объектов, которые рассматриваются как единое целое с целью изменения данных."

Hubungan:
R1. Realization dari E5 ke E4
R2. Aggregation dari E5 ke E3 "[]"
R3. Composition dari E5 ke E9 "[]"
R4. Realization dari E8 ke E6
R5. Realization dari E8 ke E7
R6. Aggregation dari E8 ke E9 "[]"
R7. Composition dari E8 ke E10 "[]"
R8. Composition dari E8 ke E11 "[]"
R9. Association dari E4 ke E6 "><"
R10. Aggregation dari E4 ke E7 "[]"
R11. Association dari E1 ke E2
R12. Composition dari E2 ke E3 "[]"
R13. Line dari E12 ke E10
