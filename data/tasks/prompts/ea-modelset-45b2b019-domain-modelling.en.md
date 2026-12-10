Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 13 elements and 11 relationships.
Title: Domain Modelling

Elements:
E1. Label "The Sales and Mfg domains may have different semantics for "customer""
E2. Grouping "Sales Domain"
E3. Grouping "Manufacturing Domain"
E4. Artifact "??? cust"
E5. DataObject "Customer" (inside E2)
E6. DataObject "Customer" (inside E3)
E7. ApplicationInterface "Mfg-Sales Interface"
E8. ApplicationInterface "Sales Interface"
E9. ApplicationInterface "Mfg Interface"
E10. Artifact "sales cust"
E11. Label "Through domain modelling one recognizes that semantic differences may exists between business domains. It is important to capture these semantics to make an educated decision how to implement it in the Conceptual Model. This decision will influence your message structures and analytics."
E12. Artifact "mfg cust"
E13. Grouping "Fulfillment Domain"

Relationships:
R1. Serving from E2 to E8 "serves"
R2. Triggering from E2 to E7 "request"
R3. Triggering from E13 to E8 "request"
R4. Triggering from E13 to E9 "request"
R5. Serving from E3 to E7 "serves"
R6. Serving from E3 to E9 "serves"
R7. Association from E4 to E7
R8. Association from E12 to E9
R9. Association from E10 to E8
R10. Line from E1 to E2
R11. Line from E1 to E3
