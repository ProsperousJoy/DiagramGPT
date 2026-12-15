Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 5 elements and 6 relationships.
Title: Toelichting Dennis en Eva

Elements:
E1. ApplicationComponent "Reïntegratie- en werkzoekendencomponent"
E2. Constraint "SuwiML berichtstandaard"
E3. Grouping "Sectorale dienstverlening"
E4. ApplicationComponent "Werkgeversinstrumentgids" (inside E3)
E5. ApplicationComponent "Werkzoekendeninstrumentgids" (inside E3)

Relationships:
R1. Flow from E1 to E5
R2. Flow from E1 to E4
R3. Flow from E4 to E1
R4. Flow from E5 to E1
R5. Association from E2 to R3
R6. Association from E2 to R1
