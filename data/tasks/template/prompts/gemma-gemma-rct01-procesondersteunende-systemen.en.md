Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 8 elements and 7 relationships.
Title: RCT01 Procesondersteunende systemen

Elements:
E1. ApplicationComponent "Zaakafhandelcomponent"
E2. ApplicationComponent "Generiek zaakafhandelcomponent"
E3. ApplicationComponent "Specifiek zaakafhandelcomponent"
E4. ApplicationComponent "Vergunning- Toezicht- Handhavingcomponent"
E5. ApplicationComponent "Subsidiecomponent"
E6. ApplicationComponent "Budgetadvies- en schuldhulpverleningcomponent"
E7. ApplicationComponent "GBA-administratiecomponent"
E8. ApplicationComponent "Meldingen openbare ruimtecomponent"

Relationships:
R1. Specialization from E3 to E1
R2. Specialization from E2 to E1
R3. Specialization from E4 to E3
R4. Specialization from E5 to E3
R5. Specialization from E7 to E3
R6. Specialization from E6 to E3
R7. Specialization from E8 to E3
