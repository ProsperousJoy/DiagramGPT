Draw the following UML diagram in UML XMI. It has 7 elements and 8 relationships.
Title: Communication_Bookshop

Elements:
E1. Interaction "Bookshop"
E2. Lifeline (no label) (inside E1)
E3. Lifeline (no label) (inside E1)
E4. Lifeline (no label) (inside E1)
E5. Lifeline (no label) (inside E1)
E6. Lifeline (no label) (inside E1)
E7. Lifeline (no label) (inside E1)

Relationships:
R1. Message with messageSort=asynchCall from E2 to E3 "checkout()"
R2. Message with messageSort=asynchCall from E3 to E4 "update_inventory()"
R3. Message with messageSort=asynchCall from E3 to E5 "make_order()"
R4. Message with messageSort=asynchCall from E3 to E6 "view_book()"
R5. Message with messageSort=asynchCall from E7 to E3 "add_to_cart()"
R6. Message with messageSort=asynchCall from E2 to E3 "find_books()"
R7. Message with messageSort=asynchCall from E3 to E4 "search()"
R8. Message with messageSort=asynchCall from E3 to E7 "get_books()"
