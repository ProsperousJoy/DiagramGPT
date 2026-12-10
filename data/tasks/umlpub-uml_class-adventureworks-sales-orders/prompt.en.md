Create a UML class diagram for the sales order side of a bicycle and outdoor-gear company. It takes orders in several currencies and runs special offers on its products.

Each "SalesOrderHeader" is one customer order with an order date, due date, ship date, status and totals. Each "SalesOrderHeader" refers to one "Customer", one "CreditCard" used for payment, one "SalesTerritory" and one "CurrencyRate". Each "SalesOrderDetail" is one line of an order: it refers to one "SalesOrderHeader" and one "SpecialOfferProduct", and stores the quantity, unit price, discount and line total. The "SalesOrderHeaderSalesReason" association links each "SalesReason" to many orders, and each order can have several reasons; a "SalesReason" has a name and a reason type.

Each "Customer" belongs to one "SalesTerritory" and can be linked to one "Store". Each "Store" has a name and a demographics description. Each "SalesTerritory" has a name, group and year-to-date sales figures.

Each "CurrencyRate" gives the average and end-of-day exchange rate from one currency to another on a date, and refers to one "Currency", which has a code and a name. Each "CreditCard" has a card type, card number and expiry date.

Each "SpecialOfferProduct" pairs one "SpecialOffer" with one "Product". A "SpecialOffer" has a description, discount percentage, type, category, start and end dates, and minimum and maximum quantities. Each "ShoppingCartItem" refers to one "Product" and has a quantity and the date it was added. Each "SalesTaxRate" has a tax type, rate and name; it has no links to other classes.
