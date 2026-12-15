Draw the following UML diagram in UML XMI. It has 29 elements and 17 relationships.
Title: ComponentDiagram_OnlineShoppingComponentDiagram

Elements:
E1. Component "WebStore"
E2. Port "productSearch"
E3. Port "searchInventory"
E4. Port "onlineShopping"
E5. Port "manageOrders"
E6. Port "userSesion"
E7. Port "userSession"
E8. Port "userSessionExt"
E9. Port "manageCustomers"
E10. Port "searchInventory" (inside E1)
E11. Port "manageOrders" (inside E1)
E12. Port "manageCustomers" (inside E1)
E13. Port "userSession" (inside E1)
E14. Port "onlineShopping" (inside E1)
E15. Port "productSearch" (inside E1)
E16. Component "Warehouses"
E17. Port "searchInventory"
E18. Port "manageInventory"
E19. Port "manageInventory" (inside E16)
E20. Port "searchInventory" (inside E16)
E21. Component "Accounting"
E22. Port "manageOrders"
E23. Port "manageInventory"
E24. Port "manageCustomers"
E25. Port "manageCustomersExt"
E26. Port "manageCustomers"
E27. Port "manageInventory" (inside E21)
E28. Port "manageOrders" (inside E21)
E29. Port "manageCustomers" (inside E21)

Relationships:
R1. Dependency from E27 to E19
R2. Dependency from E10 to E20
R3. Dependency from E11 to E28
R4. Dependency from E12 to E29
R5. Connector from E15 to E2 "Connector10"
R6. Connector from E3 to E10 "Connector11"
R7. Connector from E20 to E17 "Connector4"
R8. Connector from E18 to E19 "Connector5"
R9. Connector from E23 to E27 "Connector6"
R10. Connector from E28 to E22 "Connector7"
R11. Connector from E24 to E26 "Connector8"
R12. Connector from E25 to E29 "Connector9"
R13. Connector from E12 to E9 "Connector12"
R14. Connector from E7 to E6 "Connector13"
R15. Connector from E5 to E11 "Connector14"
R16. Connector from E4 to E14 "Connector15"
R17. Connector from E8 to E13 "Connector16"
