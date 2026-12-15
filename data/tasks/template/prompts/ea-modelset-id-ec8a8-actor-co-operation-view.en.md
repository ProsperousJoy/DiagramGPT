Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 8 elements and 6 relationships.
Title: Actor Co-operation View

Elements:
E1. BusinessActor "The Collective" (inside E7)
E2. BusinessActor "Archi" (inside E7)
E3. BusinessActor "ArchiXL" (inside E7)
E4. BusinessActor "BizzDesign" (inside E1)
E5. BusinessActor "Corso" (inside E7)
E6. BusinessActor "The Open Group" (inside E7)
E7. ? "Participants showing connections"
E8. BusinessRole "Facilitate" (inside E7)

Relationships:
R1. AssignmentRelationship from E6 to E8
R2. AggregationRelationship from E1 to E2 "Bold"
R3. AggregationRelationship from E1 to E6
R4. AggregationRelationship from E1 to E5
R5. AggregationRelationship from E1 to E3
R6. AggregationRelationship from E1 to E4
