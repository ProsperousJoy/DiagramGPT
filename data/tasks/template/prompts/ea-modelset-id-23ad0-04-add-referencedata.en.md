Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 7 elements and 7 relationships.
Title: 04_add_referencedata

Elements:
E1. BusinessService "Add Item"
E2. ApplicationComponent "datetime"
E3. ApplicationComponent "pandas"
E4. ApplicationComponent "sqlalchemy"
E5. ApplicationComponent "insert_referencedata.py"
E6. TechnologyFunction "fmg.find_dataset"
E7. Artifact "fmg.referencedata"

Relationships:
R1. Triggering from E5 to E6
R2. Realization from E5 to E1
R3. Access with accessType=Write from E5 to E7
R4. Serving from E2 to E5
R5. Serving from E3 to E5
R6. Serving from E4 to E5
R7. Flow from E6 to E5
