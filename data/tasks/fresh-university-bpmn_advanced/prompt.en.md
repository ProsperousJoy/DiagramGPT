Universitas Cahaya Nusantara (UCN) in Semarang receives applications from school leavers through its PMB office. The admission process involves the university, the applicant and a partner bank. Create a BPMN collaboration diagram of the admission process with three pools.

The pool "Applicant" contains the start event "Decides to apply", followed by the task "Submit application", the task "Pay registration fee", and the receive task "Receive result". The process ends with the end event "Result received".

The pool "University" has three lanes: "Admissions Staff", "Finance Officer" and "Faculty Reviewer". In the lane "Admissions Staff", the message start event "Application received" starts the task "Verify documents", which leads to a parallel gateway that splits the flow. One branch goes to "Confirm payment" in the lane "Finance Officer", and the other goes to "Score applicant" in the lane "Faculty Reviewer". Both branches join again in a second parallel gateway in the Admissions Staff lane, after which the task "Announce result" is followed by the end event "Admission closed". The boundary event "Payment deadline" is attached to "Confirm payment" and leads to the end event "Application expired" in the Finance Officer lane.

The pool "Bank" contains the message start event "Transfer received", followed by the service task "Post payment" and the message end event "Payment notified".

Four message flows cross pools. "Submit application" sends a message labelled "application" to "Application received". "Pay registration fee" sends a message labelled "transfer" to "Transfer received". "Payment notified" sends a message labelled "payment notification" to "Confirm payment". Finally, "Announce result" sends a message labelled "result" to "Receive result".
