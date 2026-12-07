Universitas Cahaya Nusantara (UCN) processes applications for new students through its PMB office. Create a UML activity diagram of the registration workflow, with one swimlane for each role involved.

The workflow starts in the swimlane "Applicant" with an initial node. The applicant performs "Register online" and then "Upload documents". Both activities are followed by a merge node that also receives the flow from "Request correction", so the applicant can return to it.

In the swimlane "Admissions Staff", the activity "Verify documents" leads to a decision node. If the flow is labelled "documents incomplete", staff perform "Request correction" and the flow goes back to the merge node. If it is labelled "documents valid", a fork node splits the flow into two parallel paths. One path is "Pay registration fee" in the Applicant swimlane, which continues to "Confirm payment" in the swimlane "Finance Officer". The other path is "Score applicant" in the swimlane "Faculty Reviewer". Both paths reach a join node in the Admissions Staff swimlane.

After the join, staff "Announce result" and the applicant performs "Re-register". The swimlane "Registry Officer" then carries out "Issue NIM", which ends at an activity final node.
