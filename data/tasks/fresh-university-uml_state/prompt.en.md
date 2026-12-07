In Universitas Cahaya Nusantara (UCN), an application to study moves through a series of states, from draft to the final outcome. Create a UML state machine diagram of the life of an application.

The application starts at the initial state and moves to "Draft" on "register". From "Draft" the applicant takes the transition "submit form" to "Submitted". From "Submitted", the transition "verify documents [documents valid]" leads to "Awaiting Payment". A second transition from "Submitted" back to "Draft" is labelled "request correction [documents incomplete]".

From "Awaiting Payment", the transition "payment received / issue receipt" leads to "Paid", and the transition "deadline passed" leads to "Expired". "Paid" moves to "Under Assessment" on "assessment done". From "Under Assessment", "announce result" leads to a choice pseudostate. The choice sends the application to "Accepted" when the guard "[score passes]" holds, and to "Rejected" when "[score fails]" holds.

"Accepted" moves to "Enrolled" on "re-register / issue NIM", and it can also move to "Expired" on "deadline passed". "Enrolled", "Rejected" and "Expired" each have a transition with no label to the final state.
