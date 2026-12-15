Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 9 elemen dan 8 hubungan.
Judul: ApplicationDomainEntities

Elemen:
E1. Class "Product"
E2. Class "Category"
E3. Class "Item"
E4. Class "OrderLine"
E5. Class "Order"
E6. Class "CreditCard"
E7. Class "Address"
E8. Class "Customer"
E9. Enumeration "CreditCardType"

Hubungan:
R1. Association dari ? ke ? "products_Category_Product"
R2. Association dari ? ke ? "items_Product_Item"
R3. Association dari ? ke ? "item_OrderLine_Item"
R4. Association dari ? ke ? "orderLines_Order_OrderLine"
R5. Association dari ? ke ? "creditCard_Order_CreditCard"
R6. Association dari ? ke ? "homeAddress_Customer_Address"
R7. Association dari ? ke ? "customer_Order_Customer"
R8. Association dari ? ke ? "deliveryAddress_Order_Address"
