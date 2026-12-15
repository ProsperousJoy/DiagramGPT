Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 13 elements and 13 relationships.
Title: Database

Elements:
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

Relationships:
R1. Realization from E5 to E4
R2. Aggregation from E5 to E3 "[]"
R3. Composition from E5 to E9 "[]"
R4. Realization from E8 to E6
R5. Realization from E8 to E7
R6. Aggregation from E8 to E9 "[]"
R7. Composition from E8 to E10 "[]"
R8. Composition from E8 to E11 "[]"
R9. Association from E4 to E6 "><"
R10. Aggregation from E4 to E7 "[]"
R11. Association from E1 to E2
R12. Composition from E2 to E3 "[]"
R13. Line from E12 to E10
