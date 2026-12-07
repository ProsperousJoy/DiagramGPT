Create a UML class diagram for the human resources records of a multinational company. The company has offices in several countries and organises staff into departments, jobs and reporting lines.

Each "Region" is a continent-level area, and each "Country" is in one "Region". Each "Location" is an office or site in one "Country", with a street address, postal code, city and state or province. Each "Department" is based at one "Location" and has a name. Each "Department" has one manager who is an "Employee".

Each "Employee" has a first name, last name, email, phone number, hire date, salary and optional commission percentage. Each "Employee" works in one "Department", holds one "Job", and may report to one other "Employee", who is their manager. Each "Job" has a title and a minimum and maximum salary.

Each "JobHistory" record covers a period in which an employee held an earlier job: it has a start date and an end date and refers to one "Employee", one "Job" and one "Department".
