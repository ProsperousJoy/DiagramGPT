Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 7 elements and 1 relationships.
Title: FindMe 10

Elements:
E1. ApplicationComponent "Application Component"
E2. BusinessActor "FindMe 1"
E3. BusinessActor "FindMe 3"
E4. BusinessActor "FindMe 2" (inside E2)
E5. Container "Group"
E6. BusinessRole "Business Role" (inside E5)
E7. Product "FindMe 4" (inside E5)

Relationships:
R1. Specialization from E2 to E3 "FindMe 9"
