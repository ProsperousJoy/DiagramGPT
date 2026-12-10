An invoice approval process taken from a workflow engine example, with German and English task names, three data objects and a review loop. Create a BPMN process diagram of this process.

The process starts with "Invoice received" and moves to the user task "Assign Approver". The data object "approver" is associated with "Assign Approver". The flow then goes to the user task "Approve Invoice", which is associated with the data object "approved".

From "Approve Invoice" the flow reaches the exclusive gateway "Invoice approved?". If the invoice is approved, the process continues to "Prepare Bank Transfer", then to the service task "Archive Invoice", and ends at "Invoice processed". If the invoice is not approved, the user task "Rechnung klären" is performed, and it is associated with the data object "clarified". After it, the exclusive gateway "Review successful?" decides the next step. If the review is successful, the flow returns to "Approve Invoice". Otherwise the process ends at "Invoice not processed".

Draw the process as a single pool-less flow with the loop from "Review successful?" back to "Approve Invoice", and show each data object next to the task it is associated with.
