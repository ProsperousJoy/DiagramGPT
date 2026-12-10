Create a UML class diagram for the manufacturing and inventory side of a bicycle company. The company builds products from parts listed in bills of materials, stores stock in locations and bins, runs work orders through routings, and records every stock movement.

Each "BillOfMaterial" describes how a part is built into a parent product: it has a start date, end date, level and quantity per assembly, and refers to one "Product" and one "UnitMeasure". Each "Product" has a name, product number, colour, safety stock level, reorder point, standard cost and list price. Each "Product" can belong to one "ProductModel" and one "ProductSubcategory"; each "ProductSubcategory" has a name, and each "ProductModel" has a name and a catalogue description. Each "Product" is measured in one "UnitMeasure", which has a code and a name.

Each "ProductCostHistory" record gives the standard cost of one "Product" for a period. Each "ProductInventory" record gives the quantity of one "Product" kept at one "Location", with a shelf and bin. Each "Location" has a name, cost rate and availability.

Each "WorkOrder" is an order to build a quantity of one "Product" and can be scrapped for one "ScrapReason", which has a name. Each "WorkOrderRouting" is one step of a work order: it refers to one "WorkOrder" and one "Location", and records scheduled, actual and planned dates and costs.

Each "TransactionHistory" records one stock movement of one "Product", such as a sale, purchase or work order, with its date, type, quantity and actual cost. Each "TransactionHistoryArchive" holds the older movements of one "Product" in the same form and has no links to other classes.
