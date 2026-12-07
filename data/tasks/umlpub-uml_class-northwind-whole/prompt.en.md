Create a UML class diagram for a trading company that imports speciality foods, buys them from suppliers and sells them to business customers. Its staff take orders and its shipping is done by independent carriers.

Each "Product" has a name, quantity per unit, unit price, stock and reorder level, and belongs to one "Category" (the "Category" has a name and description). Each "Product" is also supplied by one "Supplier". A "Supplier" has a company name, contact person, address, phone and homepage.

Each "Order" has an order date, required date, shipped date and freight cost, and is placed by one "Customer". Each "Order" is handled by one "Employee" and is sent by one "Shipper", who has a company name and phone number. Each "OrderDetail" is one line of an "Order": it refers to one "Order" and one "Product", and stores the unit price, quantity and discount.

Each "Customer" has a company name, contact name, address, city, country and phone. Customers can be grouped by type: the "customer_customer_demo" association links each "CustomerDemographic" to many "Customer" records, and each "Customer" can have several demographic types. A "CustomerDemographic" has a description.

Each "Employee" has a first and last name, title, birth date, hire date and address, and may report to one other "Employee", who is their manager. Employees are assigned to sales areas through the "employee_territories" association: each "Territory" is linked to many "Employee" records and each "Employee" covers several territories. Each "Territory" has a description and belongs to one "Region".

Each "UsState" record holds a US state name, abbreviation and region. It has no links to other classes.
