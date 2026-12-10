A process spread over two pools that exchange messages, with lanes and expanded sub-processes. Create a BPMN collaboration diagram of this process.

The first pool is named "Pool 1" and has one lane, "Lane 1". In that lane the process starts at "Start Event 1", moves to "Task 1", then to "Task 2", and ends at "End Event 1".

The second pool is named "Pool 2" and has two lanes, "Lane 2" and "Lane 3". In "Lane 2" the process starts at "Start Event 2" and continues to "Task 3". "Task 3" leads into the expanded sub-process "Expanded Sub-Process 1", which starts with "Start Event 3", performs "Task 4" and ends at "End Event 3". After this sub-process the flow reaches "Task 5", which ends at "End Event 2".

In "Lane 3" the flow from "Task 3" also goes into the expanded sub-process "Expanded Sub-Process 2", which starts with "Start Event 4", performs "Task 6" and ends at "End Event 4". This sub-process is followed by "End Event 5".

Two message flows connect the pools. "Message Flow 1" goes from "Task 1" in "Pool 1" to "Task 3" in "Pool 2". "Message Flow 2" goes from "Task 5" in "Pool 2" back to "Task 2" in "Pool 1".
