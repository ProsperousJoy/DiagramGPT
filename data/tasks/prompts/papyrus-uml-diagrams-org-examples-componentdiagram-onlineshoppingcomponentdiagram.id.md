Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 29 elemen dan 17 hubungan.
Judul: ComponentDiagram_OnlineShoppingComponentDiagram

Elemen:
E1. Component "WebStore"
E2. Port "productSearch"
E3. Port "searchInventory"
E4. Port "onlineShopping"
E5. Port "manageOrders"
E6. Port "userSesion"
E7. Port "userSession"
E8. Port "userSessionExt"
E9. Port "manageCustomers"
E10. Port "searchInventory" (di dalam E1)
E11. Port "manageOrders" (di dalam E1)
E12. Port "manageCustomers" (di dalam E1)
E13. Port "userSession" (di dalam E1)
E14. Port "onlineShopping" (di dalam E1)
E15. Port "productSearch" (di dalam E1)
E16. Component "Warehouses"
E17. Port "searchInventory"
E18. Port "manageInventory"
E19. Port "manageInventory" (di dalam E16)
E20. Port "searchInventory" (di dalam E16)
E21. Component "Accounting"
E22. Port "manageOrders"
E23. Port "manageInventory"
E24. Port "manageCustomers"
E25. Port "manageCustomersExt"
E26. Port "manageCustomers"
E27. Port "manageInventory" (di dalam E21)
E28. Port "manageOrders" (di dalam E21)
E29. Port "manageCustomers" (di dalam E21)

Hubungan:
R1. Dependency dari E27 ke E19
R2. Dependency dari E10 ke E20
R3. Dependency dari E11 ke E28
R4. Dependency dari E12 ke E29
R5. Connector dari E15 ke E2 "Connector10"
R6. Connector dari E3 ke E10 "Connector11"
R7. Connector dari E20 ke E17 "Connector4"
R8. Connector dari E18 ke E19 "Connector5"
R9. Connector dari E23 ke E27 "Connector6"
R10. Connector dari E28 ke E22 "Connector7"
R11. Connector dari E24 ke E26 "Connector8"
R12. Connector dari E25 ke E29 "Connector9"
R13. Connector dari E12 ke E9 "Connector12"
R14. Connector dari E7 ke E6 "Connector13"
R15. Connector dari E5 ke E11 "Connector14"
R16. Connector dari E4 ke E14 "Connector15"
R17. Connector dari E8 ke E13 "Connector16"
