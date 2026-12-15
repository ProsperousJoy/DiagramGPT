Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 9 hubungan.
Judul: Jeugdbescherming

Elemen:
E1. BusinessObject "Incident"
E2. Grouping "Jeugdbescherming"
E3. BusinessObject "Zorgelijke Situatie" (di dalam E2)
E4. BusinessObject "Leefgebied" (di dalam E2)
E5. BusinessObject "Informering" (di dalam E2)
E6. BusinessObject "NatuurlijkPersoon"
E7. BusinessObject "AanvraagOfMelding"
E8. BusinessObject "Zorgmelding" (di dalam E2)
E9. BusinessObject "Medewerker"

Hubungan:
R1. Association dengan isDirected=true dari E8 ke E9 "betrokken professional"
R2. Association dengan isDirected=true dari E8 ke E6 "betrokkenen"
R3. Association dengan isDirected=true dari E8 ke E6 "betreft"
R4. Specialization dari E8 ke E7
R5. Association dengan isDirected=true dari E8 ke E3 "naar aanleiding van"
R6. Association dengan isDirected=true dari E3 ke E1 "berust op"
R7. Association dengan isDirected=true dari E3 ke E4 "toelichting"
R8. Association dengan isDirected=true dari E5 ke E6 "informering"
R9. Association dengan isDirected=true dari E1 ke E5 "informering"
