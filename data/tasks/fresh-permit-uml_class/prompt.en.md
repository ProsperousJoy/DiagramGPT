The Investment and One-Stop Integrated Service Office (DPMPTSP) of Sleman Regency issues building approval permits (PBG). Create a UML class diagram of the core data model of a permit application.

The abstract class "Officer" is the generalization of four classes: "Front-desk officer", "Technical verifier", "Field inspector" and "Head of office", each inheriting from it.

The class "Permit application" is central. The "Applicant" submits it (association labelled "submits"). "Permit application" contains "Document" objects (composition labelled "contains"). It concerns a "Building" and has a status, the enumeration "Application status" (association labelled "has status"). The application is "verified by" the "Technical verifier" and "requires" an "Inspection" (association). The "Inspection" is "performed by" the "Field inspector". The application is "settled by" a "Payment" and "results in" a "Permit". The "Head of office" "signs" the "Permit".

Each officer class is a specialised kind of officer who handles part of the application, so the diagram shows the shared role of officers at the top and the specific responsibilities below. The class "Document" shows the uploaded files that belong to one application.
