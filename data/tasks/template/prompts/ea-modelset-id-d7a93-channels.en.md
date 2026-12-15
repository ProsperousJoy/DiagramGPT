Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 13 elements and 16 relationships.
Title: Channels

Elements:
E1. Artifact "WS<sys.Profile>"
E2. BusinessProcess "Add people to a channel"
E3. Artifact "CDoc<sys.LinkedWorkspace>"
E4. BusinessProcess "Join a channel"
E5. BusinessProcess "Leave a channel"
E6. Artifact "CDoc<sys.WorkspacePrincipal>"
E7. Artifact "WS<Workspace>"
E8. BusinessProcess "Create a channel"
E9. Artifact "CDoc<WorkspaceChannel>"
E10. BusinessProcess "Add a channel to multiple workspaces"
E11. Artifact "WS<Channel>"
E12. BusinessProcess "Unlink a channel from a workspace"
E13. Artifact "CDoc<ChannelWorkspace>"

Relationships:
R1. Association from E10 to E13
R2. Specialization from E2 to E4
R3. Association from E8 to E9
R4. Association from E8 to E11
R5. Association from E4 to E3
R6. Association from E4 to E6
R7. Association from E5 to E3
R8. Association from E5 to E6
R9. Composition from E7 to E9 "[]"
R10. Composition from E7 to E6 "[]"
R11. Association from E9 to E10
R12. Composition from E1 to E3 "[]"
R13. Aggregation from E11 to E9 "[]"
R14. Composition from E11 to E13 "[]"
R15. Association from E12 to E9
R16. Association from E12 to E13
