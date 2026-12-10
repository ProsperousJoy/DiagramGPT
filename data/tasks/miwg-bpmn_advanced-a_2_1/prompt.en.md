A small order handling process that tests how a split and a merge are drawn when the sequence flows carry different kinds of labels and conditions. Create a BPMN process diagram of this flow.

The process starts at the "Start Event" and continues to "Task 1". From there the flow reaches the gateway "Gateway (Split Flow)", which sends the flow into "Task 2", "Task 3" and "Task 4". The path to "Task 2" is the default path of the gateway. From "Task 2" the flow goes to the "End Event" under a condition, and it also goes on directly to "Task 3". "Task 4" sends the flow to the gateway "Gateway (Merge Flows)" under a condition, and it also goes directly to "Task 3". "Task 3" leads to "Gateway (Merge Flows)", and that gateway leads to the "End Event".

Use gateway symbols for both gateways and show every flow described above, including the two branches that reach "Task 3" from different steps. Do not add any other elements.
