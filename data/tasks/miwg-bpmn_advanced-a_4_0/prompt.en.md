A process spread over two pools that exchange messages, with lanes and expanded sub-processes. Create a BPMN collaboration diagram of this process.

The top pool is named "Pool". In it, the process starts at "Start Event 1", moves to "Task 1", then to "Task 2", and ends at "End Event 1". Below it is a second pool with no name, divided into two lanes: "Lane 1" above and "Lane 2" below.

In "Lane 1" the process starts at "Start Event 2" and continues to "Task 3". "Task 3" leads into the expanded sub-process "Expanded Sub-Process 1", which starts with "Start Event 3", performs "Task 4" and ends at "End Event 3". After this sub-process the flow reaches "Task 5", which ends at "End Event 2".

In "Lane 2" the flow from "Task 3" also goes into the expanded sub-process "Expanded Sub-Process 2", which starts with "Start Event 4", performs "Task 6" and ends at "End Event 4". The sub-process is followed by "End Event 5".

Two message flows connect the pools. "Message Flow 1" goes from "Task 1" in the top pool to "Task 3" in the second pool. "Message Flow 2" goes from "Task 5" in the second pool back to "Task 2" in the top pool.
