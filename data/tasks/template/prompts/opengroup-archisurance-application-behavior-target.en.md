Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 10 relationships.
Title: Application Behavior (Target)

Elements:
E1. BusinessFunction "Actuarial"
E2. BusinessObject "Aggregate Customer Information"
E3. BusinessFunction "Underwriting"
E4. BusinessProcess "Calculate Insurance Premium"
E5. DataObject "Customer Profile Data"
E6. ApplicationComponent "Data Warehousing Solution"
E7. ApplicationProcess "Process Data" (inside E6)
E8. ApplicationProcess "Aggregate Data" (inside E7)
E9. ApplicationProcess "Analyze Data" (inside E7)
E10. ApplicationProcess "Report Data" (inside E7)
E11. Artifact "Real-Time Customer Data"
E12. TechnologyFunction "Data Acquisition"

Relationships:
R1. Flow from E12 to E8
R2. Association from R1 to E11
R3. Serving from E6 to E1
R4. Flow from E10 to E4
R5. Association from R4 to E5
R6. Triggering from E9 to E10
R7. Triggering from E8 to E9
R8. Flow from E4 to E3
R9. Flow from E4 to E1
R10. Association from R9 to E2
