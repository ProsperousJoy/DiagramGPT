Bank Pesisir Nusantara is a fictional regional development bank owned by a provincial government. Its main branch in Cabang Utama gives small-business loans, such as People's Business Credit (KUR), to traders, fishers and workshop owners. Each application is checked for documents, identity, credit history and collateral before the bank decides.

Create a BPMN process diagram of how the branch handles a small-business loan application from receipt to disbursement.

The process starts with a start event named "Application received". The flow goes to the task "Register application". From there it reaches an unlabelled merge point, which is where the process continues to the task "Check document completeness". This task leads to the decision "Complete?". If the answer is "no", the flow goes to the task "Request missing documents", and from there it returns to the same merge point so that the documents are checked again. If the answer is "yes", the flow goes to the task "Verify e-KTP at Dukcapil".

After that check, the decision "e-KTP valid?" follows. If the answer is "yes", the flow continues to the task "Check SLIK at OJK". Then the decision "SLIK acceptable?" follows; on "yes" the flow goes to the task "Survey collateral", and then to the decision "Collateral sufficient?". On "yes" the flow goes to the task "Calculate credit score", which is followed by the task "Analyse credit".

After the analysis, the decision "Amount above Rp 50 million?" is taken. On "yes" the flow goes to the task "Credit committee approval". On "no" it goes to the task "Branch manager approval". Both approval tasks flow into a second unlabelled merge point, which leads to the decision "Approved?".

If "Approved?" is "yes", the flow goes to the task "Sign loan contract", then to the task "Register credit life insurance", then to the task "Disburse loan", then to the task "Generate repayment schedule", and the process ends with an end event named "Loan disbursed".

The rejection side works as follows. The "no" answer of "e-KTP valid?", the "no" answer of "SLIK acceptable?", the "no" answer of "Collateral sufficient?" and the "no" answer of "Approved?" all lead to a third unlabelled merge point. From there the flow goes to the task "Notify rejection", and then to the end event "Application rejected".

Nothing sits inside a lane or pool: all tasks, decisions and events are placed directly in the one process. Every flow has a single direction, from the element where it starts to the element where it ends.
