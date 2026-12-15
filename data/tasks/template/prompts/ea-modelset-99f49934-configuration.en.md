Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 8 elements and 9 relationships.
Title: Configuration

Elements:
E1. DataObject "(sub)domain"
E2. Label "Configuration per stage/site"
E3. DataObject "URL-pattern (regex from URL)"
E4. DataObject "Configuration"
E5. DataObject "URI-pattern (regex from subject-URI)"
E6. DataObject "Accept format"
E7. Label "GUI representation might differ from machine readable formats, but should contain the same information"
E8. DataObject "Data profile (actual data)"

Relationships:
R1. Aggregation from E4 to E3
R2. Aggregation from E4 to E5
R3. Aggregation from E4 to E8
R4. Association from E4 to E6
R5. Association from E4 to E1
R6. Line from E2 to E1
R7. Line from E2 to E4
R8. Line from E7 to E6
R9. Line from E7 to E4
