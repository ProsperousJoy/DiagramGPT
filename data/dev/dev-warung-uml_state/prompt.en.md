Warung Bu Sari is a family-run eating place with about twelve tables. An order moves through the states placed, cooking, ready and served, and is then paid. A customer can cancel an order until the kitchen has started cooking, and a cancelled order is closed without payment.

Create a UML state machine diagram of the life cycle of an order.

The diagram starts from an unlabelled initial state that leads into "Placed". From "Placed", the transition labelled "kitchenAccepts" moves the order to "Cooking", while the transition labelled "customerCancels" moves it to "Cancelled". From "Cooking", the transition labelled "mealDone" moves it to "Ready", and from "Ready" the transition labelled "waiterDelivers" moves it to "Served". From "Served", the transition labelled "payBill [amount correct] / print receipt" moves it to "Paid". "Paid" leads to the unlabelled final state, and "Cancelled" also leads directly to that same final state without any payment.
