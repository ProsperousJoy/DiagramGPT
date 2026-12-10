Universitas Cahaya Nusantara (UCN) keeps records of applicants, students, programs, documents, test scores and payments during admission. Create a UML class diagram of the core admission data model.

The abstract class "Person" is the generalization of four classes: "Applicant", "Student", "Admissions Staff" and "Faculty Reviewer", each of which inherits from it.

The class "Application" is the central class. An "Applicant" submits an "Application" (association). "Application" contains "Document" objects (composition, labelled "contains"). Its association labels describe the other relations: it "applies to" a "Program", it is "paid by" a "Payment", and it "has" a "Test Score". An "Application" "becomes" a "Student" once accepted. "Admissions Staff" "verifies" the application, and "Faculty Reviewer" "records" test scores. The "Application" has a dependency labelled "has state" on the enumeration "Application Status".

The "Faculty" class aggregates the "Program" class, labelled "offers".

The model covers the whole admission record: the applicant's documents, the test scores taken by each application and the payment that settles the registration fee. The diagram shows the shared role of "Person" at the top and the specific roles of each participant below.
