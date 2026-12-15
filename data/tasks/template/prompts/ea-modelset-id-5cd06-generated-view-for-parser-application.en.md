Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 5 elements and 1 relationships.
Title: Generated View for Parser Application

Elements:
E1. ApplicationComponent "Parser Application"
E2. ApplicationComponent "Ingress Component" (inside E1)
E3. ApplicationComponent "Rules Component" (inside E1)
E4. ApplicationComponent "Egress Component" (inside E1)
E5. ApplicationComponent "Portal Application"

Relationships:
R1. Triggering from E5 to E1
