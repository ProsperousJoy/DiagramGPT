Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 10 hubungan.
Judul: 222 Basic Flow with Associated Element, expanded to business layer

Elemen:
E1. Label "222 Basic Flow with Associated Element, expanded to business layer"
E2. Label "You use a process if you are thinking of a causally-related set of behaviors ('activities') that in the end produce something, normally a service or an object. Business Process is thus an outside-in way of dividing up business behavior, based on what the behavior actually produces."
E3. BusinessObject "Order (Business Object)"
E4. Label "You use a function if you are thinking of a grouping of related behavior based on -- for instance -- same tools, same skills or same role that performs it. Business Function can thus be seen as an inside-out way of dividing up business behavior, based on what it is capable of."
E5. BusinessProcess "[Sales] Make Sale (Business Process)"
E6. BusinessProcess "[Accounting] Register a Sale (Business Process)"
E7. ApplicationFunction "[Sales System] Sales (Application Function)"
E8. ApplicationFunction "[Accounting App] Accounting (Application Function)"
E9. Artifact "Order Message (Artifact)"

Hubungan:
R1. Realization dari E8 ke E6
R2. Flow dari E7 ke E8
R3. Association dari R2 ke E9
R4. Realization dari E7 ke E5
R5. Realization dari E9 ke E3
R6. Flow dari E5 ke E6
R7. Access dengan accessType=Write dari E5 ke E3
R8. Access dengan accessType=Read dari E6 ke E3
R9. Association dari E3 ke R2
R10. Association dari E3 ke R6
