Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 6 hubungan.
Judul: Capability Instance

Elemen:
E1. Label (tanpa label)
E2. Label (tanpa label)
E3. DataObject "Data Subject Area"
E4. Capability "Business Capability"
E5. BusinessProcess "Business Process"
E6. Capability "Business Capability Instance"
E7. BusinessRole "Organizaitonal Function"
E8. ValueStream "Value Stream Stage"
E9. ApplicationFunction "Application Function"

Hubungan:
R1. Specialization dari E6 ke E4 "contextualises"
R2. Serving dari E6 ke E8 "accomplishes"
R3. Realization dari E3 ke E6 "contextualises"
R4. Realization dari E5 ke E6 "contextualises"
R5. Realization dari E7 ke E6 "contextualises"
R6. Realization dari E9 ke E6 "contextualises"
