A process in which a sub-process is interrupted by events attached to its edge, so that the flow can leave the sub-process early. Create a BPMN process diagram of this process.

The process starts at the "Start Event", goes to "Task 1" and then enters the collapsed sub-process "Collapsed Sub-Process". When the sub-process completes normally, the flow continues to "Task 2" and then to "End Event 1".

Two boundary events are attached to the edge of "Collapsed Sub-Process" and watch it while it runs. The non-interrupting event "Boundary Intermediate Event Non-Interrupting Message" leads to "Task 3", which then finishes at "End Event 1", while the sub-process keeps running. The interrupting event "Boundary Intermediate Event Interrupting Escalation" stops the sub-process and leads to "Task 4", which finishes at "End Event 2".

Draw the two boundary events on the lower edge of the sub-process, and show each one leaving the sub-process through its own path.
