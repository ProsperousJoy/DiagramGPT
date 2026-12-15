Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 7 elemen dan 8 hubungan.
Judul: Communication_Bookshop

Elemen:
E1. Interaction "Bookshop"
E2. Lifeline (tanpa label) (di dalam E1)
E3. Lifeline (tanpa label) (di dalam E1)
E4. Lifeline (tanpa label) (di dalam E1)
E5. Lifeline (tanpa label) (di dalam E1)
E6. Lifeline (tanpa label) (di dalam E1)
E7. Lifeline (tanpa label) (di dalam E1)

Hubungan:
R1. Message dengan messageSort=asynchCall dari E2 ke E3 "checkout()"
R2. Message dengan messageSort=asynchCall dari E3 ke E4 "update_inventory()"
R3. Message dengan messageSort=asynchCall dari E3 ke E5 "make_order()"
R4. Message dengan messageSort=asynchCall dari E3 ke E6 "view_book()"
R5. Message dengan messageSort=asynchCall dari E7 ke E3 "add_to_cart()"
R6. Message dengan messageSort=asynchCall dari E2 ke E3 "find_books()"
R7. Message dengan messageSort=asynchCall dari E3 ke E4 "search()"
R8. Message dengan messageSort=asynchCall dari E3 ke E7 "get_books()"
