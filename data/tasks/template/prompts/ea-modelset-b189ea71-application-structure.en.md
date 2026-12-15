Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 5 elements and 3 relationships.
Title: Application Structure

Elements:
E1. Grouping "DMS light"
E2. ApplicationComponent "Web Server" (inside E1)
E3. ApplicationComponent "Web Application" (inside E1)
E4. ApplicationComponent "OCR Scan Utility" (inside E1)
E5. ApplicationComponent "Database" (inside E1)

Relationships:
R1. Triggering from E3 to E5 "SQL statements"
R2. Triggering from E2 to E3 "HTTP request"
R3. Triggering from E4 to E2 "document files and meta data"
