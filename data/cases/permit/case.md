# Case: Building Permit Office, Sleman Regency

The Investment and One-Stop Integrated Service Office (DPMPTSP) of Sleman Regency, Special Region of Yogyakarta, issues building approval permits (PBG, Persetujuan Bangunan Gedung) for shops, offices and warehouses.

## People and roles
An **Applicant** wants to build or change a building. A **Front-desk officer** receives applications and checks that the documents are complete. A **Technical verifier**, seconded from the technical agency **Dinas PUPR** (Public Works and Spatial Planning), checks the technical plan: land use, building coefficients, structure and fire safety. A **Field inspector** visits the site when a visit is needed. The **Head of office** gives the final approval and signs the permit.

## Process
1. The applicant submits the application and uploads the documents through the Permit Portal. Applications may also arrive from the central **OSS System** (Online Single Submission), which sends the business data to the portal.
2. The front-desk officer checks the documents. If something is missing, he or she requests a revision. The applicant has 30 days to resubmit. If the deadline passes, the application is rejected.
3. The technical verifier verifies the technical plan. The target is 14 days; if the verifier is still working after 14 days, the case is escalated to the head of office. For larger or higher-risk buildings a site visit is needed, and the field inspector inspects the site and uploads an inspection report. For small simple buildings the verifier may decide that no visit is needed. Verification and the site visit can run at the same time.
4. If the plan is not technically compliant, the application is rejected and the applicant receives a rejection notice.
5. If the plan is technically compliant, the front-desk officer calculates the retribution (the building fee, based on floor area) and issues a payment bill. The applicant pays the retribution at the **Regional Bank** (Bank Pembangunan Daerah). The bank confirms the payment to the portal.
6. After payment is confirmed, the head of office signs the permit with the **E-Signature Service**. The front-desk officer then issues the permit to the applicant and the portal updates the permit status in the OSS System.

## Information kept
The office keeps the permit **applications**, the **applicants**, the **documents** that belong to each application, the **inspections**, the **payments** and the issued **permits**. Each application concerns one **building** and has a status: submitted, under review, revision requested, approved or rejected. During its life an application moves from draft to submitted, document check, revision requested, technical verification, awaiting payment, awaiting signature and permit issued, or to rejected.

## IT systems and infrastructure
- The **Permit Portal** is the web application used by applicants and officers. It offers an online application form and keeps application records in a **Permit Database**, reached through a data interface.
- The **Document Management System** stores uploaded documents and archived permits.
- The **E-Signature Service** applies certified electronic signatures to permits.
- The **OSS System** and the **Regional Bank** are external; the portal exchanges data with them through interfaces (application intake, permit status, payment).
- The portal runs on an application server and a database server, both hosted in the **Government Data Centre** of the regency, which provides a database service to the portal.
