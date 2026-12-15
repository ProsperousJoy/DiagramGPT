Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 10 relationships.
Title: 222 Basic Flow with Associated Element, expanded to business layer

Elements:
E1. Label "222 Basic Flow with Associated Element, expanded to business layer"
E2. Label "You use a process if you are thinking of a causally-related set of behaviors ('activities') that in the end produce something, normally a service or an object. Business Process is thus an outside-in way of dividing up business behavior, based on what the behavior actually produces."
E3. BusinessObject "Order (Business Object)"
E4. Label "You use a function if you are thinking of a grouping of related behavior based on -- for instance -- same tools, same skills or same role that performs it. Business Function can thus be seen as an inside-out way of dividing up business behavior, based on what it is capable of."
E5. BusinessProcess "[Sales] Make Sale (Business Process)"
E6. BusinessProcess "[Accounting] Register a Sale (Business Process)"
E7. ApplicationFunction "[Sales System] Sales (Application Function)"
E8. ApplicationFunction "[Accounting App] Accounting (Application Function)"
E9. Artifact "Order Message (Artifact)"

Relationships:
R1. Realization from E8 to E6
R2. Flow from E7 to E8
R3. Association from R2 to E9
R4. Realization from E7 to E5
R5. Realization from E9 to E3
R6. Flow from E5 to E6
R7. Access with accessType=Write from E5 to E3
R8. Access with accessType=Read from E6 to E3
R9. Association from E3 to R2
R10. Association from E3 to R6
