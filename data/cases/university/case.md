# Case: Universitas Cahaya Nusantara, Semarang

Universitas Cahaya Nusantara (UCN) is a fictional private university in Semarang, Central Java. It has about 6,000 students in four faculties (Engineering, Economics and Business, Education, Health Sciences) and offers around 20 study programs. Every year it admits new students (penerimaan mahasiswa baru, PMB) in three waves.

## People and roles
- **Applicant**: a school leaver who wants to study at UCN.
- **Admissions Staff**: work in the PMB office, check documents, correct applications and announce results.
- **Faculty Reviewer**: a lecturer who scores the entrance test or reviews the portfolio of applicants to creative programs.
- **Finance Officer**: confirms that registration fees and re-registration payments have arrived.
- **Registry Officer**: works in the academic registry (BAAK) and creates the student record and the student number (NIM).

## Admission process
The overall flow is called Process Admission, followed by Enrol Student, and together they make up the Admission Service offered to applicants. An applicant starts by registering online on the PMB portal and filling in the application form, choosing a study program. The applicant then uploads documents: ID card, school certificate and photo. Admissions Staff verify the documents. If they are incomplete, staff request a correction and the applicant uploads them again; otherwise the applicant pays the registration fee. The portal asks the payment gateway for a virtual account number, and the applicant pays by transfer to the bank. The bank sends a payment notification, and the Finance Officer confirms the payment.

After payment, applicants take an entrance test (most programs) or have a portfolio reviewed (design and architecture programs). Faculty Reviewers score the applicant. The Admissions Staff then announce the result. An accepted applicant must re-register (daftar ulang) before a deadline; applicants who miss it lose their place. After re-registration the Registry Officer enrols the student and issues the NIM. The data of every new student is then reported to PDDikti, the national higher education database of the ministry.

## Information kept
UCN keeps an applicant record (personal data, chosen program, status), program data (code, quota, faculty), uploaded documents, test scores, payments (virtual account, amount, date) and the student record (NIM, program, enrolment date). An application moves through states: draft, submitted, awaiting payment, paid, under assessment, accepted or rejected, enrolled, or expired.

## External parties
- A partner **Bank** provides virtual accounts and sends payment notifications.
- **PDDikti** receives reports on new students.

## IT systems and infrastructure
- The **PMB Portal** is the web application for applicants and PMB staff, with a web interface, and offers the Registration Service. It stores documents in a document storage, sends e-mail and WhatsApp messages through a notification service and keeps applicant data in the applicant database.
- **SIAKAD**, the academic information system, holds student records and offers the Student Records Service. It sends reports to PDDikti through a PDDikti connector.
- The **Payment Gateway** talks to the bank and offers a payment API to the portal.
- The PMB Portal runs on a cloud server with a web server. The applicant database and SIAKAD data are kept in a database system on a database server in the campus data centre. The cloud server provides a hosting service, and the database system provides a database service.
