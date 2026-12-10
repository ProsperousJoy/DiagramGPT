Create a UML class diagram for the staff records of a company. The records track employees, the departments they work in, the managers of each department, and changes over time to their job titles and salaries.

Each "Employee" has an employee number, birth date, first name, last name, gender and hire date. Each "Department" has a department number and a name.

Each "DeptEmp" record says that an employee worked in a department for a period: it has a from date and a to date, and refers to one "Employee" and one "Department". Each "DeptManager" record says that an employee managed a department for a period, with a from date and a to date, and refers to one "Employee" and one "Department".

Each "Title" record gives a job title held by an employee for a period, with a from date and a to date, and belongs to one "Employee". Each "Salary" record gives the amount an employee was paid for a period, with a from date and a to date, and belongs to one "Employee".
