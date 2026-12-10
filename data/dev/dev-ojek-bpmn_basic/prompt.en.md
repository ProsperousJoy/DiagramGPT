Ojek online services carry one passenger on a motorbike over short urban distances. A driver on the platform receives ride offers in the app and decides whether to take them. After each trip the driver's status returns to available.

Create a BPMN process diagram of a driver's decision process when a ride offer arrives.

The process starts with the start event "Ride offer received". The driver does the task "Review pickup and fare", and then makes the decision "Accept offer?". The "yes" branch goes to "Go to pickup", then "Carry passenger", then "Confirm drop-off", and this branch ends at an unlabelled merge point. The "no" branch goes to "Decline offer" and also ends at that same merge point. From the merge point the flow continues to "Update availability" and ends at the end event "Driver available".
