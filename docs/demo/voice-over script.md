# Campus Lost and Found Desk

## Voice-over script for one presenter

Start each section at its timestamp. Follow the on-screen captions and pause briefly while each action finishes. The video includes music. Record your narration separately.

### 0:00–0:45 · Introduction

Welcome to Campus Lost and Found Desk, a Python web app for managing found items on campus. Imagine someone finds an umbrella at the main gate and an ID holder at the library on the same day. A campus desk needs to keep those reports in order, find items quickly when someone asks, and correct a mistake if an item is marked as claimed too early. This web app runs Python in your browser using Pyodide. I’ll explain how the data structures work together, then show the web app processing the sample reports, undoing a claim, and searching the item directory.

### 0:45–1:30 · Item lifecycle

A report starts with the item name and where it was found. The program assigns an ID and puts it in a pending queue. Once someone at the desk processes the report, the item appears in the unclaimed list and becomes searchable in the directory. If the owner picks up the item, the desk marks it as claimed. It disappears from the pickup list, but its directory record stays available. The undo stack lets the desk restore the latest claim. All of this runs within one session. Refresh demo clears my changes and reloads the three sample reports in this tab.

### 1:30–2:20 · Item ADT + queue

Here are the first two pieces of the implementation. The found item class keeps the ID, name, found location, and claim status together. The directory and the unclaimed list can refer to the same item, so changing the claim status is reflected when I search for it. For the report queue, the head points to the oldest pending report, and the tail points to the newest. Enqueue attaches a new report at the tail. Front reads the oldest report without taking it out. Dequeue takes that report from the head. When the last report is removed, both ends are empty and ready for a new report.

### 2:20–3:10 · Linked list + stack

The unclaimed list holds one node for each item that is ready for pickup. The application appends newly processed items at the tail. When someone claims an item, the list walks from the head to find its ID and links around the matching node. The claim stack has a different job. Each successful claim pushes that item onto the top. Peek previews the latest claim, and pop removes it. If I claim the umbrella and then the water bottle, the water bottle is the first item restored when I undo. The application adds the restored item to the end of the pickup list.

### 3:10–4:00 · Binary search tree

The item directory is a binary search tree keyed by numeric ID. To find a record, the code compares the requested ID with the current node. A smaller ID goes left, a larger ID goes right, and an equal ID gives us the item. Inserting a new record follows the same comparisons until there is an empty spot. The in-order traversal visits the left side, the node, and then the right side, so the directory shows IDs in ascending order. The sample reports enter in increasing ID order. That gives this tree a right-skewed shape, which matters when we talk about efficiency.

### 4:00–5:00 · Intake

I’m opening the Campus Lost and Found Desk web app on GitHub Pages. Pyodide runs Python right here in the browser. Three sample reports appear on the left, in the order they arrived. The umbrella from the main gate is first. I can preview it without removing it. I’ll click Process next. Watch the umbrella move into the item directory. The count drops to two. The ID holder from the library is now at the front. I’ll process the ID holder. Its record appears directly below the umbrella. That leaves the water bottle from the computer lab. One more click adds the bottle to the directory and empties the queue. The IDs read one-oh-one, one-oh-two, and one-oh-three. I’ll select Unclaimed to see what’s ready for pickup.

### 5:00–6:00 · Claims

All three items are available. Let’s record two pickups. First, I’ll click Claim beside the umbrella. Its button changes to a Claimed label. Next, I’ll claim the water bottle. That makes it the most recent claim. Which item is still available? I’ll switch the filter back to Unclaimed. Only the ID holder remains. Now suppose I clicked the bottle by mistake. I’ll click Undo claim once. The bottle is available again. The stack reverses the most recent claim first. Under Unclaimed, I can now see the ID holder and the bottle together. When I switch to Claimed, only the umbrella appears. That confirms the undo affected just one record.

### 6:00–7:00 · Directory

I’ll return to All items and search by ID. I’ll enter one-oh-three. The directory shows the bottle and its location. Now I’ll try nine-nine-nine, an ID we haven’t assigned. There’s no matching item. The app suggests another ID or status. Clearing the search brings back all three records in ascending ID order. Suppose the ID holder was entered in error. It’s still unclaimed. I’ll click the cross beside that record and confirm the deletion. Searching for one-oh-two again gives no match. I’ll clear the search to check which records remain. The umbrella is still claimed, and the bottle is available.

### 7:00–8:00 · Empty states and new reports

Process next is disabled because there’s nothing waiting. I’ll undo the umbrella claim. Now both items are available. Undo claim is disabled because the stack is empty. Let’s enter a new report without refreshing the page. I’ll choose Report an item. The form asks for two details. For the item name, I’ll type Blue backpack. For the location where it was found, I’ll enter Library. I’ll click Add to queue. The app assigns the next ID, one-oh-four. The backpack is waiting on the left. It hasn’t reached the directory yet. When I click Process next, the backpack appears beside the other records. Refresh demo clears our changes and restores the three original reports.

### 8:00–8:50 · Time complexity

A queue operation takes constant time because the implementation keeps direct references to both ends. The stack operations also take constant time because they act on the top node. Appending to the unclaimed list takes constant time with a tail pointer, but removing an item by ID can take linear time because the matching item might be near the end. Searching the BST takes time proportional to its height. Finding the root is constant time. Random insertion order gives logarithmic average search time, but increasing IDs make this BST skew to the right. In that case its worst-case search, like a linear scan, can examine all the records.

### 8:50–9:40 · Space + verification

Each item record stores a fixed set of fields. The queue, stack, linked list, and tree each use space proportional to the number of nodes they currently hold. The basic queue and stack operations need constant extra space. A sorted tree traversal visits every node and uses an auxiliary stack for the path it is following. That takes linear time and up to space proportional to the tree height. To verify the implementation, I checked the web app workflow for arrival order, undo order, linked-list updates, search, deletion, and empty states. The repository also includes nine automated tests that cover those workflows and individual structure behavior.

### 9:40–10:00 · Closing

Campus Lost and Found Desk uses each data structure for a task you can observe in the app. The demonstration shows how reports move through the system, how a claim can be corrected, and how the same item stays searchable. Thank you for watching Campus Lost and Found Desk, from the first report to the final return.
