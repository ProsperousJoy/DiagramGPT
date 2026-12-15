Draw the following UML diagram in UML XMI. It has 9 elements and 8 relationships.
Title: ApplicationDomainEntities

Elements:
E1. Class "Product"
E2. Class "Category"
E3. Class "Item"
E4. Class "OrderLine"
E5. Class "Order"
E6. Class "CreditCard"
E7. Class "Address"
E8. Class "Customer"
E9. Enumeration "CreditCardType"

Relationships:
R1. Association from ? to ? "products_Category_Product"
R2. Association from ? to ? "items_Product_Item"
R3. Association from ? to ? "item_OrderLine_Item"
R4. Association from ? to ? "orderLines_Order_OrderLine"
R5. Association from ? to ? "creditCard_Order_CreditCard"
R6. Association from ? to ? "homeAddress_Customer_Address"
R7. Association from ? to ? "customer_Order_Customer"
R8. Association from ? to ? "deliveryAddress_Order_Address"
