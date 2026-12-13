# Campus Lost and Found Desk

## Voice-over script for one presenter

If you want to introduce yourself by name, add it after the opening sentence. Start each section at its timestamp and leave a short pause when a command or result appears. The video uses brief sound effects at transitions and key actions. Record your voice separately so you can adjust the sound-effect level under your narration.

### 0:00–0:45 · Introduction

Welcome to Campus Lost and Found Desk, a lost-and-found prototype for Marikina Polytechnic College. Imagine someone finds an umbrella at the main gate and an ID holder at the library on the same day. A campus desk needs to keep those reports in order, find items quickly when someone asks, and correct a mistake if an item is marked as claimed too early. This project handles those tasks in a Python console app. I’ll explain how the data structures work together, then show the real program processing the sample reports, undoing a claim, and searching the item directory.

### 0:45–1:30 · Follow one item through the system

A report starts with the item name and where it was found. The program assigns an ID and puts it in a pending queue. Once someone at the desk processes the report, the item appears in the unclaimed list and becomes searchable in the directory. If the owner picks up the item, the desk marks it as claimed. It disappears from the pickup list, but its directory record stays available. The undo stack lets the desk restore the latest claim. All of this runs within one session. Closing the program clears the data, and the sample file lets me restart the demonstration.

### 1:30–2:20 · The item ADT and report queue

Here are the first two pieces of the implementation. The found item class keeps the ID, name, found location, and claim status together. The directory and the unclaimed list can refer to the same item, so changing the claim status is reflected when I search for it. For the report queue, the head points to the oldest pending report, and the tail points to the newest. Enqueue attaches a new report at the tail. Front reads the oldest report without taking it out. Dequeue takes that report from the head. When the last report is removed, both ends are empty and ready for a new report.

### 2:20–3:10 · The linked list and undo stack

The unclaimed list holds one node for each item that is ready for pickup. The application appends newly processed items at the tail. When someone claims an item, the list walks from the head to find its ID and links around the matching node. The claim stack has a different job. Each successful claim pushes that item onto the top. Peek previews the latest claim, and pop removes it. If I claim the umbrella and then the water bottle, the water bottle is the first item restored when I undo. The application adds the restored item to the end of the pickup list.

### 3:10–4:00 · The binary search tree

The item directory is a binary search tree keyed by numeric ID. To find a record, the code compares the requested ID with the current node. A smaller ID goes left, a larger ID goes right, and an equal ID gives us the item. Inserting a new record follows the same comparisons until there is an empty spot. The in-order traversal visits the left side, the node, and then the right side, so the directory prints IDs in ascending order. The sample reports enter in increasing ID order. That gives this tree a right-skewed shape, which matters when we talk about efficiency.

### 4:00–5:00 · Demonstration 1 · Process reports in arrival order

I’m starting the console app with the sample option. The sample file queues three reports: the umbrella at the main gate, the ID holder at the library, and the water bottle in the engineering lab. I’ll enter option nine to preview the first report. The preview shows the umbrella, ID one-oh-one. Now I’ll enter option two to process the next report. The result is still the umbrella, which confirms that the preview left the queue untouched. Two more uses of option two process the ID holder and then the bottle. The order of these results matches the order in which the reports entered the queue. I can now show all three items in the unclaimed list.

### 5:00–6:00 · Demonstration 2 · Claim and undo

Here are the three records available for pickup. I’ll choose option four and enter one-oh-one to claim the umbrella. I’ll use option four again with one-oh-three for the water bottle. When I open the unclaimed list, only the ID holder is left. I’ll now select option five exactly once. The application restores the water bottle because its claim was recorded last. Look at the new unclaimed list: it contains the ID holder and the water bottle. The umbrella is still claimed. The queue and the stack both record a sequence, but their removal rules produce different results. The queue processes the oldest pending report, and the stack reverses the newest successful claim.

### 6:00–7:00 · Demonstration 3 · Search, sort, and delete

I’ll search for ID one-oh-three. The directory finds the water bottle and shows that it is unclaimed again. If I search for nine-nine-nine, I get an item-not-found message. Option seven prints the full directory in ascending ID order, including the umbrella, which still shows as claimed. For deletion, I’ll use option eight on ID one-oh-two, the unclaimed ID holder. In practice, this option is for an incorrect record that staff needs to remove. A second search for that ID returns no match. Deletion also removes the item from the unclaimed list, so the lookup and the pickup list agree.

### 7:00–8:00 · Demonstration 4 · Check edge cases

Now I’ll try processing another report after all three have been handled. The app reports that there are no pending reports. Next, I’ll try to claim the umbrella again. Its status is already claimed, so the program rejects the action. That matters because a repeated claim should never add an extra entry to the undo stack. I’ll also enter letters where the app expects an item ID. The console prompts me for a positive whole number. Finally, I’ll undo the umbrella claim. A second undo reports that there are no claims left. These checks help keep the directory, pickup list, and claim history consistent even when someone makes a mistake.

### 8:00–8:50 · Big-O time complexity

A queue operation takes constant time because the implementation keeps direct references to both ends. The stack operations also take constant time because they act on the top node. Appending to the unclaimed list takes constant time with a tail pointer, but removing an item by ID can take linear time because the matching item might be near the end. Searching the BST takes time proportional to its height. Finding the root is constant time. Random insertion order gives logarithmic average search time, but increasing IDs make this BST skew to the right. In that case its worst-case search, like a linear scan, can examine all the records.

### 8:50–9:40 · Big-O space and verification

Each item record stores a fixed set of fields. The queue, stack, linked list, and tree each use space proportional to the number of nodes they currently hold. The basic queue and stack operations need constant extra space. A sorted tree traversal visits every node and uses an auxiliary stack for the path it is following. That takes linear time and up to space proportional to the tree height. To verify the implementation, I checked the real console workflow for arrival order, undo order, linked-list updates, search, deletion, and empty states. The repository also includes nine automated tests that cover those workflows and individual structure behavior.

### 9:40–10:00 · Closing

Campus Lost and Found Desk uses each data structure for a task you can observe in the app. The demonstration shows how reports move through the system, how a claim can be corrected, and how the same item stays searchable. Thank you for watching Campus Lost and Found Desk, from the first report to the final return.
