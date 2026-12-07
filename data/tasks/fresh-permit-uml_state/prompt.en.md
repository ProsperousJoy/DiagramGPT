At the DPMPTSP office of Sleman Regency, a building permit application moves through a series of states from draft to a final outcome. Create a UML state machine diagram of the life of a permit application.

The application starts at the initial state and moves to "Draft" without a label. From "Draft", "submit" leads to "Submitted", and "assign officer" leads to "Document check". From "Document check", the transition "check done [documents incomplete] / notify applicant" leads to "Revision requested", while "check done [documents complete]" leads to "Technical verification".

"Revision requested" has two outgoing transitions. "resubmit" returns the application to "Document check". "30 days expired / send rejection notice" leads to "Rejected".

From "Technical verification", "verification done" leads to a choice pseudostate. The guard "[compliant] / issue payment bill" leads to "Awaiting payment", and the guard "[not compliant] / send rejection notice" leads to "Rejected". "Awaiting payment" moves to "Awaiting signature" on "payment confirmed". "Awaiting signature" moves to "Permit issued" on "sign / issue permit". "Permit issued" and "Rejected" each have an unlabelled transition to the final state.
