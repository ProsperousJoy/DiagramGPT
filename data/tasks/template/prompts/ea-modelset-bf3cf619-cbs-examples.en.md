Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 8 elements and 8 relationships.
Title: CBS Examples

Elements:
E1. ApplicationComponent "CBS: Personal drive (H-drives)"
E2. Requirement "Technical data protection must match policy requirements"
E3. ApplicationComponent "CBS: Department drive/institute drive (G-drive)"
E4. Requirement "Manage access according to policy"
E5. ApplicationComponent "CBS: Work-related drives"
E6. Requirement "Support for collaboration"
E7. ApplicationComponent "CBS: OneDrive"
E8. ApplicationComponent "CBS: Safe cloud storage"

Relationships:
R1. Association from E7 to E4
R2. Association from E4 to E5
R3. Association from E6 to E7
R4. Association from E6 to E8
R5. Association from E2 to E5
R6. Association from E2 to E3
R7. Association from E2 to E1
R8. Association from E2 to E8
