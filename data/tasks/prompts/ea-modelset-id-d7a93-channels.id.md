Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 13 elemen dan 16 hubungan.
Judul: Channels

Elemen:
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

Hubungan:
R1. Association dari E10 ke E13
R2. Specialization dari E2 ke E4
R3. Association dari E8 ke E9
R4. Association dari E8 ke E11
R5. Association dari E4 ke E3
R6. Association dari E4 ke E6
R7. Association dari E5 ke E3
R8. Association dari E5 ke E6
R9. Composition dari E7 ke E9 "[]"
R10. Composition dari E7 ke E6 "[]"
R11. Association dari E9 ke E10
R12. Composition dari E1 ke E3 "[]"
R13. Aggregation dari E11 ke E9 "[]"
R14. Composition dari E11 ke E13 "[]"
R15. Association dari E12 ke E9
R16. Association dari E12 ke E13
