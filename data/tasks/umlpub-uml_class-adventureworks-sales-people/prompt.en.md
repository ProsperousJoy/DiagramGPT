Create a UML class diagram for the sales force of a bicycle and outdoor-gear company. Sales people are assigned to sales territories, have quotas, and their results are tracked over time.

Each "SalesPerson" is an employee who sells, with a sales quota, bonus, commission percentage and year-to-date and last-year sales. Each "SalesPerson" is linked to one "Employee" and is assigned to one "SalesTerritory". Each "SalesPersonQuotaHistory" record gives a sales quota for a date and refers to one "SalesPerson". Each "SalesTerritoryHistory" record covers a period in which a "SalesPerson" was assigned to a "SalesTerritory", with a start date and an end date, and refers to one "SalesPerson" and one "SalesTerritory".

Each "SalesTerritory" has a name, a group, year-to-date and last-year sales and cost figures, and belongs to one "CountryRegion". Each "StateProvince" has a code and a name, belongs to one "CountryRegion" and is part of one "SalesTerritory"; each "CountryRegion" has a code and a name. Each "Address" has address lines, a city and a postal code, and is located in one "StateProvince". Each "Store" refers to one "BusinessEntity" and is looked after by one "SalesPerson".

Each "Employee" has a national ID number, login, job title, birth date, gender, hire date and organisation node, and refers to one "Person". Each "Person" has a person type, title, first name, last name and email promotion setting, and refers to one "BusinessEntity"; each "BusinessEntity" is a record that other classes refer to.

Each "Customer" refers to one "Person", can be linked to one "Store", and belongs to one "SalesTerritory". Each "SalesOrderHeader" is a customer order that refers to one "Customer", one "SalesPerson", one "SalesTerritory" and one "Address" for delivery.
