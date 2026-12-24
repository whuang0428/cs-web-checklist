# A2 9618 Chapter 19: Computational Thinking and Problem-Solving

<div class="chapter-meta"><strong>A2 9618 · Papers 3–4</strong><span>9618 · 2027–2029 · Version 3</span></div>

## Official Syllabus Checklist

Revise: algorithm tracing and comparison; linear and binary search; bubble and insertion sort; stacks, queues, linked lists, trees and graphs; Big O time and space complexity; recursion and call-stack unwinding.

> **Paper 3 focus:** explain, trace and compare algorithms, abstract data types, complexity and recursion.
>
> **Paper 4 focus:** implement, run and test algorithms and data structures. This project uses **Java console mode**. Pseudocode remains essential for planning and tracing before implementation.

## Core Knowledge

## Chapter at a Glance

### Choose and trace algorithms

<span lang="zh-CN">先确认前置条件，再逐步跟踪状态。</span>

- Linear search works on unsorted data; binary search requires sorted data.
- Bubble sort swaps adjacent out-of-order items; insertion sort inserts each item into a sorted prefix.
- A trace must show index, comparison and changed data, not only the final answer.

**Exam cue:** state why an algorithm suits this data set.

### Implement abstract data types

<span lang="zh-CN">操作规则和底层表示要分开解释。</span>

- A stack is LIFO; a queue is FIFO.
- Each linked-list node holds data and a link to the next node. The array implementation below uses indexes as links, with separate heads for the active and free lists.
- A binary search tree follows an ordering rule; a graph models items as vertices and connections as edges.

**Exam cue:** explain both the operation and the pointer/index change.

### Compare efficiency

<span lang="zh-CN">复杂度描述输入规模增长时的趋势。</span>

- State time and auxiliary space separately.
- Link `O(1)`, `O(log n)`, `O(n)` or `O(n²)` to the actual access, split or loop.

**Exam cue:** do not call an algorithm “fast” without a growth-rate reason.

### Control recursion

<span lang="zh-CN">递归必须有可达的终止条件。</span>

- Every call reduces the problem towards a base case.
- Parameters and return addresses are stored on the call stack.
- Results combine while calls unwind.

**Exam cue:** show the calls going down and the returned values coming back.

---

## Syllabus Map

| Requirement | Evidence in this chapter |
|---|---|
| Trace and compare searching/sorting | Worked Examples 1 and 2 |
| Use pseudocode and Java implementations | Search and Sort Patterns |
| Explain stack, queue and linked-list operations | Abstract Data Types and Worked Example 3 |
| Explain tree operations and graph features/use | Trees and Graphs |
| Use Big O time and space | Complexity and Worked Example 4 |
| Write and trace recursion | Recursion and practice |

## Search and Sort Patterns

Sources: [9618/32 · May/June 2024 · Q8(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_32.pdf#page=10); [9618/32 · May/June 2024 · Q8(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_32.pdf#page=11); [9618/41 · October/November 2023 · Q2(c)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_41.pdf#page=18); [9618/31 · May/June 2024 · Q10(a), 10(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_31.pdf#page=12); [9618/43 · May/June 2025 · Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_43.pdf#page=20); [9618/43 · May/June 2025 · Q2(e)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_43.pdf#page=26); [9618/42 · May/June 2024 · Q3(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_42.pdf#page=38); [9618/42 · May/June 2024 · Q3(c)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_42.pdf#page=43); [9618/42 · May/June 2024 · Q3(d)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_42.pdf#page=47).

Linear search compares each item in order. It has worst-case time `O(n)` and works without sorting. Binary search compares the middle item, discards half of a **sorted** range and repeats; its worst-case time is `O(log n)`.

These pseudocode examples use an array with capacity 100. `High` is the final occupied index (−1 for an empty array, otherwise 0–99). A function receives an array parameter; a sorting procedure uses `BYREF` so that its changes affect the caller's array. The local `High` parameter is passed by value.

Pseudocode for linear search:

```text
FUNCTION LinearSearch(Values : ARRAY[0:99] OF INTEGER, Target : INTEGER, High : INTEGER) RETURNS INTEGER
    DECLARE Index : INTEGER
    FOR Index <- 0 TO High
        IF Values[Index] = Target THEN
            RETURN Index
        ENDIF
    NEXT Index
    RETURN -1
ENDFUNCTION
```

Pseudocode for binary search, with `High` supplied as the final valid array index:

```text
FUNCTION BinarySearch(Values : ARRAY[0:99] OF INTEGER, Target : INTEGER, High : INTEGER) RETURNS INTEGER
    DECLARE Low, Middle : INTEGER
    Low <- 0
    WHILE Low <= High
        Middle <- (Low + High) DIV 2
        IF Values[Middle] = Target THEN
            RETURN Middle
        ELSE
            IF Values[Middle] < Target THEN
                Low <- Middle + 1
            ELSE
                High <- Middle - 1
            ENDIF
        ENDIF
    ENDWHILE
    RETURN -1
ENDFUNCTION
```

Bubble sort repeatedly compares neighbours and swaps them. Insertion sort maintains a sorted prefix and shifts larger values before inserting the current value. Both are `O(n²)` in the worst case; insertion sort can be efficient for small or nearly sorted data.

Pseudocode for bubble sort, using a flag to stop after a pass with no swap:

```text
PROCEDURE BubbleSort(BYREF Values : ARRAY[0:99] OF INTEGER, BYVAL High : INTEGER)
    DECLARE Index, Temp : INTEGER
    DECLARE Swapped : BOOLEAN
    Swapped <- TRUE
    WHILE High > 0 AND Swapped = TRUE
        Swapped <- FALSE
        FOR Index <- 0 TO High - 1
            IF Values[Index] > Values[Index + 1] THEN
                Temp <- Values[Index]
                Values[Index] <- Values[Index + 1]
                Values[Index + 1] <- Temp
                Swapped <- TRUE
            ENDIF
        NEXT Index
        High <- High - 1
    ENDWHILE
ENDPROCEDURE
```

Pseudocode for insertion sort:

```text
PROCEDURE InsertionSort(BYREF Values : ARRAY[0:99] OF INTEGER, BYVAL High : INTEGER)
    DECLARE Current, Item, Position : INTEGER
    DECLARE Moving : BOOLEAN
    FOR Current <- 1 TO High
        Item <- Values[Current]
        Position <- Current - 1
        Moving <- TRUE
        WHILE Position >= 0 AND Moving = TRUE
            IF Values[Position] > Item THEN
                Values[Position + 1] <- Values[Position]
                Position <- Position - 1
            ELSE
                Moving <- FALSE
            ENDIF
        ENDWHILE
        Values[Position + 1] <- Item
    NEXT Current
ENDPROCEDURE
```

In Java, pass the number of stored items as `used` (the pseudocode's `High + 1`). For `[7, 3, 0, 0]` with two stored values, sort only indexes 0 and 1. The last two slots are spare capacity. Computing the midpoint from the distance between bounds avoids adding two large indexes.

```java
import java.util.Arrays;

class Ch19SearchSortDemo {
    static int binarySearch(int[] values, int target, int used) {
        if (used < 0 || used > values.length) throw new IllegalArgumentException("used");
        int low = 0;
        int high = used - 1;
        while (low <= high) {
            int middle = low + (high - low) / 2;
            if (values[middle] == target) return middle;
            if (values[middle] < target) low = middle + 1;
            else high = middle - 1;
        }
        return -1;
    }

    static void insertionSort(int[] values, int used) {
        if (used < 0 || used > values.length) throw new IllegalArgumentException("used");
        for (int current = 1; current < used; current++) {
            int item = values[current];
            int position = current - 1;
            while (position >= 0 && values[position] > item) {
                values[position + 1] = values[position];
                position--;
            }
            values[position + 1] = item;
        }
    }

    public static void main(String[] args) {
        int[] values = {7, 3, 5, 2};
        insertionSort(values, values.length);
        if (!Arrays.equals(values, new int[]{2, 3, 5, 7})) throw new AssertionError();
        if (binarySearch(values, 5, values.length) != 2) throw new AssertionError();
        int[] partial = {7, 3, 0, 0};
        insertionSort(partial, 2);
        if (!Arrays.equals(partial, new int[]{3, 7, 0, 0})) throw new AssertionError();
        if (binarySearch(partial, 0, 2) != -1) throw new AssertionError();
    }
}
```

## Worked Example 1 — Trace Binary Search

Search `[4, 9, 15, 21, 28, 33, 40]` for `28`.

| Step | Low | High | Middle | Value | Action |
|---:|---:|---:|---:|---:|---|
| 1 | 0 | 6 | 3 | 21 | target larger, so `Low = 4` |
| 2 | 4 | 6 | 5 | 33 | target smaller, so `High = 4` |
| 3 | 4 | 4 | 4 | 28 | return index 4 |

The sorted-data precondition permits half of the remaining range to be discarded.

## Worked Example 2 — Trace One Insertion

The sorted prefix is `[3, 6, 10, 14]` and the next item is `8`: save `8`; shift `14` and `10` right; stop at `6`; insert `8` to obtain `[3, 6, 8, 10, 14]`. Saving the item first prevents it being overwritten.

## Abstract Data Types

Sources: [9618/32 · May/June 2023 · Q11(a)(i), 11(a)(ii), 11(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_32.pdf#page=12); [9618/41 · October/November 2024 · Q3(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_41.pdf#page=26); [9618/41 · October/November 2024 · Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_41.pdf#page=28); [9618/41 · October/November 2024 · Q3(c)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_41.pdf#page=31); [9618/41 · October/November 2024 · Q3(d)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_41.pdf#page=33); [9618/31 · October/November 2023 · Q10(a), 10(b), 10(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_31.pdf#page=8); [9618/31 · May/June 2023 · Q11(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_31.pdf#page=8); [9618/31 · May/June 2023 · Q11(b), 11(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_31.pdf#page=9); [9618/42 · October/November 2024 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_42.pdf#page=18); [9618/42 · October/November 2024 · Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_42.pdf#page=19); [9618/42 · October/November 2024 · Q2(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_42.pdf#page=20); [9618/42 · October/November 2024 · Q2(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_42.pdf#page=22); [9618/42 · October/November 2024 · Q2(f)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_42.pdf#page=26). Pointer initial values are implementation-specific, not universal definitions.

An ADT defines permitted operations independently of its representation. A stack removes the most recently inserted item; a queue removes the earliest remaining item. Before updating an array implementation, check the full/empty condition and follow the question’s pointer convention: some top/tail pointers identify the last occupied slot, while others identify the next free slot. A circular queue also wraps at the array boundary.

| ADT | Rule | Core operations | Typical representation |
|---|---|---|---|
| Stack | LIFO | push, pop, peek | array plus top pointer |
| Queue | FIFO | enqueue, dequeue | circular array plus front/rear/count |
| Linked list | pointer order | insert, delete, find | data and next arrays, start/free pointers |
| Binary search tree | smaller left, larger right | insert, find, traverse | linked nodes or array records |
| Graph | vertices and edges | describe connections; justify use | graph ADT |

### Required operations in pseudocode

Sources: [9618/41 · October/November 2024 · Q3(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_41.pdf#page=26); [9618/41 · October/November 2024 · Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_41.pdf#page=28); [9618/41 · October/November 2024 · Q3(c)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_41.pdf#page=31); [9618/41 · October/November 2024 · Q3(d)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_41.pdf#page=33); [9618/42 · October/November 2024 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_42.pdf#page=18); [9618/42 · October/November 2024 · Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_42.pdf#page=19); [9618/42 · October/November 2024 · Q2(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_42.pdf#page=20); [9618/42 · October/November 2024 · Q2(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_42.pdf#page=22); [9618/42 · October/November 2024 · Q2(f)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_42.pdf#page=26); [9618/43 · May/June 2025 · Q3(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_43.pdf#page=36); [9618/43 · May/June 2025 · Q3(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_43.pdf#page=37); [9618/43 · May/June 2025 · Q3(b)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_43.pdf#page=38); [9618/43 · May/June 2025 · Q3(b)(iv)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_43.pdf#page=40); [9618/41 · May/June 2025 · Q1(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_41.pdf#page=7); [9618/41 · May/June 2025 · Q1(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_41.pdf#page=9); [9618/41 · May/June 2025 · Q1(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_41.pdf#page=13); [9618/41 · May/June 2025 · Q3(c)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_41.pdf#page=35); [9618/41 · May/June 2025 · Q3(c)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_41.pdf#page=37); [9618/41 · May/June 2025 · Q3(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_41.pdf#page=40); [9618/31 · October/November 2024 · Q11(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_31.pdf#page=17).

These templates expose the boundary checks and pointer/index changes that an ADT trace must show. Here the payload is an integer, `MaxIndex=9`, `Capacity=10`, and the arrays use indexes 0–9. Initially `Top=-1`, `Front=0`, `Rear=9` and `Count=0`. The construction tasks below use different pointer conventions. Check the stated meaning of each index before deciding when to move it.

```text
PROCEDURE Push(Item : INTEGER)
    IF Top = MaxIndex THEN
        OUTPUT "Stack full"
    ELSE
        Top <- Top + 1
        Stack[Top] <- Item
    ENDIF
ENDPROCEDURE

PROCEDURE Pop(BYREF Item : INTEGER, BYREF Success : BOOLEAN)
    IF Top = -1 THEN
        Success <- FALSE
    ELSE
        Item <- Stack[Top]
        Top <- Top - 1
        Success <- TRUE
    ENDIF
ENDPROCEDURE

PROCEDURE Enqueue(Item : INTEGER)
    IF Count = Capacity THEN
        OUTPUT "Queue full"
    ELSE
        Rear <- (Rear + 1) MOD Capacity
        Queue[Rear] <- Item
        Count <- Count + 1
    ENDIF
ENDPROCEDURE

PROCEDURE Dequeue(BYREF Item : INTEGER, BYREF Success : BOOLEAN)
    IF Count = 0 THEN
        Success <- FALSE
    ELSE
        Item <- Queue[Front]
        Front <- (Front + 1) MOD Capacity
        Count <- Count - 1
        Success <- TRUE
    ENDIF
ENDPROCEDURE
```

`Success` makes the empty-structure contract explicit: the caller uses `Item` only when `Success = TRUE`. This avoids a function path that has no return value.

For an array linked list, insertion removes the first node from the free list and connects it into the live chain. Search follows `NextPointer` until the item or null pointer is reached. Deletion reconnects the previous node around the target and returns the removed node to the free list; the `ArrayLinkedList` example below implements all three operations.

For these object-based binary-search-tree templates, `KeyType` represents INTEGER. The supplied class `NodeType` has accessible fields `Key`, `Left` and `Right`; its constructor stores the given key and sets both child references to `NULL`. A variable of this class holds a reference to a node. The [construction drill](#algorithm-construction-drill) and [Paper 3 insertion task](paper-3-review.md#question-7-algorithms-and-recursion-10) use fully specified array representations.

```text
FUNCTION TreeFind(Node : NodeType, Target : KeyType) RETURNS BOOLEAN
    WHILE Node <> NULL
        IF Target = Node.Key THEN
            RETURN TRUE
        ELSE
            IF Target < Node.Key THEN
                Node <- Node.Left
            ELSE
                Node <- Node.Right
            ENDIF
        ENDIF
    ENDWHILE
    RETURN FALSE
ENDFUNCTION

FUNCTION TreeInsert(Node : NodeType, Item : KeyType) RETURNS NodeType
    DECLARE NewNode : NodeType
    IF Node = NULL THEN
        NewNode <- NEW NodeType(Item)
        RETURN NewNode
    ENDIF
    IF Item < Node.Key THEN
        Node.Left <- TreeInsert(Node.Left, Item)
    ELSE
        IF Item > Node.Key THEN
            Node.Right <- TreeInsert(Node.Right, Item)
        ENDIF
    ENDIF
    RETURN Node
ENDFUNCTION

FUNCTION TreeDelete(Node : NodeType, Target : KeyType) RETURNS NodeType
    DECLARE Successor : NodeType
    IF Node = NULL THEN
        RETURN NULL
    ENDIF
    IF Target < Node.Key THEN
        Node.Left <- TreeDelete(Node.Left, Target)
    ELSE
        IF Target > Node.Key THEN
            Node.Right <- TreeDelete(Node.Right, Target)
        ELSE
            IF Node.Left = NULL THEN
                RETURN Node.Right
            ENDIF
            IF Node.Right = NULL THEN
                RETURN Node.Left
            ENDIF
            Successor <- SmallestNode(Node.Right)
            Node.Key <- Successor.Key
            Node.Right <- TreeDelete(Node.Right, Successor.Key)
        ENDIF
    ENDIF
    RETURN Node
ENDFUNCTION

FUNCTION SmallestNode(Node : NodeType) RETURNS NodeType
    WHILE Node.Left <> NULL
        Node <- Node.Left
    ENDWHILE
    RETURN Node
ENDFUNCTION
```

`SmallestNode` requires a non-null node; `TreeDelete` calls it only when both children exist. Tree deletion is an extension: leaf (replace by null), one child (replace by that child), and two children (copy the in-order successor/predecessor, then delete that copied node). Required binary-tree algorithm construction focuses on finding and inserting items.

### Dictionary ADT

Sources: [9618/41 · October/November 2025 · Q3(c) MS](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_41.pdf#page=28); [9618/41 · October/November 2025 · Q3(d) MS](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_41.pdf#page=29) ([QP Q3(c), Q3(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_qp_41.pdf#page=10)); [9618/41 · October/November 2025 · Q3(f) MS](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_41.pdf#page=33) ([QP Q3(f)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_qp_41.pdf#page=11)); [9618/31 · May/June 2023 · Q3(b) MS](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_31.pdf#page=4) ([QP](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_qp_31.pdf#page=4)). Related questions assess keyed storage and retrieval, hashing and collision handling in a hash table or random file. Dictionary ADT terminology, deletion and tombstones are not assessed in these parts.

A dictionary stores **key–value pairs** and supports `insert(key, value)`, `find(key)` and `delete(key)`. Keys are unique even when values repeat. It may be represented by parallel key/value arrays, a binary search tree, or a hash table. With open-address hashing, insertion and search must use the same probe sequence; deletion uses a tombstone rather than an empty slot so later colliding keys remain reachable.

Here `Capacity` is positive and `NOT_FOUND` is a reserved value of `ValueType` that cannot be stored. If all values are valid data, return a separate success flag alongside the value.

```text
FUNCTION DictionaryFind(TargetKey : KeyType) RETURNS ValueType
    DECLARE Index : INTEGER
    DECLARE Count : INTEGER
    Index <- Hash(TargetKey)
    FOR Count <- 1 TO Capacity
        IF State[Index] = EMPTY THEN
            RETURN NOT_FOUND
        ENDIF
        IF State[Index] = OCCUPIED AND Keys[Index] = TargetKey THEN
            RETURN Values[Index]
        ENDIF
        Index <- (Index + 1) MOD Capacity
    NEXT Count
    RETURN NOT_FOUND
ENDFUNCTION
```

### ArrayLinkedList

Sources: [9618/41 · October/November 2024 · Q3(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_41.pdf#page=26); [9618/41 · October/November 2024 · Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_41.pdf#page=28); [9618/41 · October/November 2024 · Q3(c)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_41.pdf#page=31); [9618/41 · October/November 2024 · Q3(d)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_41.pdf#page=33); [9618/32 · October/November 2023 · Q9(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_32.pdf#page=7).

`StartPointer` identifies the first live node. `FreeListPointer` identifies the first unused node. Deleting a node must return it to the free list. This example requires positive capacity and rejects null strings before allocating a node.

```java
class Ch19ArrayLinkedListDemo {
    static class ArrayLinkedList {
        private final String[] data;
        private final int[] next;
        private int startPointer = -1;
        private int freeListPointer;

        ArrayLinkedList(int capacity) {
            if (capacity <= 0) throw new IllegalArgumentException("capacity");
            data = new String[capacity];
            next = new int[capacity];
            for (int i = 0; i < capacity - 1; i++) next[i] = i + 1;
            next[capacity - 1] = -1;
            freeListPointer = 0;
        }

        boolean insertFront(String value) {
            if (value == null || freeListPointer == -1) return false;
            int node = freeListPointer;
            freeListPointer = next[node];
            data[node] = value;
            next[node] = startPointer;
            startPointer = node;
            return true;
        }

        int find(String target) {
            int current = startPointer;
            while (current != -1) {
                if (data[current].equals(target)) return current;
                current = next[current];
            }
            return -1;
        }

        boolean delete(String target) {
            int current = startPointer;
            int previous = -1;
            while (current != -1 && !data[current].equals(target)) {
                previous = current;
                current = next[current];
            }
            if (current == -1) return false;
            if (previous == -1) startPointer = next[current];
            else next[previous] = next[current];
            next[current] = freeListPointer;
            freeListPointer = current;
            return true;
        }
    }

    public static void main(String[] args) {
        ArrayLinkedList list = new ArrayLinkedList(2);
        if (!list.insertFront("A") || list.insertFront(null)) throw new AssertionError();
        if (list.find("A") == -1 || !list.insertFront("B")) throw new AssertionError();
        if (list.insertFront("C") || !list.delete("A")) throw new AssertionError();
        if (!list.insertFront("C") || list.find("C") == -1) throw new AssertionError();
    }
}
```

### TwoStackQueue

Sources: [9618/31 · May/June 2023 · Q11(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_31.pdf#page=9). The cited answer transfers on insertion; the code below transfers on removal. Both must preserve FIFO; do not combine their pointer steps.

The input stack receives new items. When the output stack is empty, all input items move to it; this reversal makes the oldest item appear on top.

```java
import java.util.ArrayDeque;
import java.util.Deque;

class Ch19TwoStackQueueDemo {
    static class TwoStackQueue<T> {
        private final Deque<T> input = new ArrayDeque<>();
        private final Deque<T> output = new ArrayDeque<>();
        void enqueue(T item) { input.push(item); }
        T dequeue() {
            if (output.isEmpty()) while (!input.isEmpty()) output.push(input.pop());
            if (output.isEmpty()) throw new IllegalStateException("queue empty");
            return output.pop();
        }
    }
    public static void main(String[] args) {
        TwoStackQueue<String> queue = new TwoStackQueue<>();
        queue.enqueue("first"); queue.enqueue("second");
        if (!queue.dequeue().equals("first") || !queue.dequeue().equals("second")) throw new AssertionError();
    }
}
```

## Worked Example 3 — Delete from an Array Linked List

If `StartPointer = 2` and the live chain is `2 → 5 → 1 → -1`, deleting node `5` sets `NextPointer[2] = NextPointer[5]`, then `NextPointer[5] = FreeListPointer`, then `FreeListPointer = 5`. The first change repairs the live chain; the last two recycle the node.

## Trees and Graphs

Sources: [9618/32 · October/November 2024 · Q11(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_32.pdf#page=13); [9618/32 · October/November 2024 · Q11(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_32.pdf#page=14); [9618/32 · October/November 2024 · Q11(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_32.pdf#page=15); [9618/31 · October/November 2024 · Q11(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_31.pdf#page=15); [9618/31 · October/November 2024 · Q11(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_31.pdf#page=16); [9618/31 · October/November 2024 · Q11(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_31.pdf#page=17); [9618/41 · May/June 2025 · Q3(a)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_41.pdf#page=30); [9618/41 · May/June 2025 · Q3(c)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_41.pdf#page=35); [9618/41 · May/June 2025 · Q3(c)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_41.pdf#page=37); [9618/41 · May/June 2025 · Q3(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_41.pdf#page=40); [9618/42 · May/June 2024 · Q2(a)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_42.pdf#page=21); [9618/42 · May/June 2024 · Q2(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_42.pdf#page=27); [9618/42 · May/June 2024 · Q2(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_42.pdf#page=29); [9618/42 · May/June 2024 · Q2(b)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_42.pdf#page=33); [9618/42 · October/November 2025 · Q3(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_42.pdf#page=27); [9618/42 · October/November 2025 · Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_42.pdf#page=29); [9618/32 · May/June 2025 · Q6(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_32.pdf#page=7).

A **BinarySearchTree** stores smaller keys to the left and larger keys to the right. Begin a search at the root, compare the target with the node data and follow the corresponding pointer until found or null. In-order traversal visits the left subtree, node and right subtree to produce ascending keys. Use the question’s null-pointer value and draw pointers from the correct left/right field.

A **graph** is an ADT that represents items or places as **vertices** and their relationships as **edges**. An edge may be directed or undirected and may store a weight such as distance, time or cost. A graph is suitable when a problem involves many-to-many connections, such as a route network, social network or dependency map. Candidates need to describe these key features and justify graph use for a situation; they are not required to write code for a graph structure in Section 19.

```java
import java.util.ArrayList;
import java.util.List;

class Ch19TreeDemo {
    static class Node { int key; Node left, right; Node(int key) { this.key = key; } }
    static class BinarySearchTree {
        Node root;
        void insert(int key) { root = insert(root, key); }
        private Node insert(Node node, int key) {
            if (node == null) return new Node(key);
            if (key < node.key) node.left = insert(node.left, key);
            else if (key > node.key) node.right = insert(node.right, key);
            return node;
        }
        boolean find(int key) {
            Node current = root;
            while (current != null) {
                if (key == current.key) return true;
                current = key < current.key ? current.left : current.right;
            }
            return false;
        }
        void inOrder(Node node, List<Integer> output) {
            if (node == null) return;
            inOrder(node.left, output); output.add(node.key); inOrder(node.right, output);
        }
    }
    public static void main(String[] args) {
        BinarySearchTree tree = new BinarySearchTree();
        tree.insert(20); tree.insert(10); tree.insert(30);
        List<Integer> values = new ArrayList<>(); tree.inOrder(tree.root, values);
        if (!tree.find(10) || !values.equals(List.of(10, 20, 30))) throw new AssertionError();
    }
}
```

## Complexity

Sources: [9618/32 · May/June 2024 · Q8(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_32.pdf#page=11); [9618/31 · May/June 2024 · Q10(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_31.pdf#page=13); [9618/33 · May/June 2025 · Q12(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_33.pdf#page=15).

| Pattern | Time | Reason |
|---|---|---|
| array access by index | `O(1)` | one direct access |
| binary search | `O(log n)` | range halves each step |
| linear search/traversal | `O(n)` | up to every item visited |
| two nested full loops | `O(n²)` | about `n × n` operations |

Space complexity describes how memory use grows with input size. **Auxiliary space** counts extra working storage; state explicitly when the input is excluded. Recursion may require `O(n)` auxiliary call-stack space even without a separate array. The cited search questions assess growth rates; these space distinctions are supplementary clarification.

## Recursion

Sources: [9618/31 · May/June 2023 · Q12(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_31.pdf#page=9); [9618/31 · May/June 2023 · Q12(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_31.pdf#page=10); [9618/42 · May/June 2024 · Q3(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_42.pdf#page=38); [9618/42 · May/June 2024 · Q3(d)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_42.pdf#page=47); [9618/43 · May/June 2025 · Q2(e)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_43.pdf#page=26); [9618/43 · October/November 2025 · Q3(a)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_43.pdf#page=32); [9618/33 · May/June 2025 · Q13](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_33.pdf#page=16); [9618/32 · October/November 2025 · Q12(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_32.pdf#page=17); [9618/33 · October/November 2025 · Q11](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_33.pdf#page=13).

Recursion is suitable when a problem is naturally defined in smaller versions of itself, such as tree traversal, divide-and-conquer search, directory traversal or processing a recursively defined grammar. Prefer iteration when a simple loop expresses the task clearly and deep recursion could exhaust stack memory.

At each recursive call, the compiler/runtime creates a **stack frame** containing the return address, parameters and local variables. Frames are pushed while calls descend. When the base case returns, frames are popped in reverse order and each suspended calculation continues; this is **unwinding**. Missing progress causes infinite recursion, while excessive depth can cause stack overflow.

```java
class Ch19RecursionDemo {
    static long factorial(int value) {
        if (value < 0 || value > 20) throw new IllegalArgumentException("expected 0 to 20");
        if (value <= 1) return 1;
        return value * factorial(value - 1);
    }
    public static void main(String[] args) {
        if (factorial(0) != 1 || factorial(5) != 120
                || factorial(20) != 2432902008176640000L) throw new AssertionError();
        for (int invalid : new int[]{-1, 21}) {
            try { factorial(invalid); throw new AssertionError("accepted " + invalid); }
            catch (IllegalArgumentException expected) { System.out.println("Rejected " + invalid); }
        }
    }
}
```

The largest factorial that fits in a Java `long` is `20!`. Reject larger inputs before multiplying so the result cannot silently wrap around.

## Worked Example 4 — Calls and Unwinding

For `factorial(4)` the calls descend as `4 → 3 → 2 → 1`. The base case returns `1`. Unwinding gives `2`, then `6`, then `24`. The base case prevents infinite recursion; the reducing parameter makes that case reachable.

## Recursion Transfer Drill

For a non-negative integer `n` up to 50, a score is `n + 1` when `n < 2`. Otherwise it is `n` plus the score for `n - 2`.

1. Write a recursive Java method `score(int n)`. Explain which call is recursive and why it must terminate. **[3]**
2. Trace `score(7)`. Record each argument on entry and each value returned, in execution order. **[3]**
3. Compare counting the nodes of a branching tree with adding the values of a long array. Justify using recursion for one and a loop for the other. **[2]**

### Recursion Transfer Drill Answers

1. Correct base case **[1]** and recursive sum **[1]**. The method calls itself with an argument two smaller, so a valid input reaches 0 or 1 **[1]**.

```java
class ScoreTrace {
    static int score(int n) {
        if (n < 2) return n + 1;
        return n + score(n - 2);
    }
    public static void main(String[] args) {
        if (score(0) != 1 || score(7) != 17 || score(50) != 651) throw new AssertionError();
    }
}
```

2. Enter with `7 → 5 → 3 → 1` **[1]**. The base call returns `2` **[1]**. Resume the suspended calls in reverse order, returning `3 + 2 = 5`, `5 + 5 = 10`, `7 + 10 = 17` **[1]**.
3. Each subtree is a smaller instance of the same counting problem, so recursive calls express the branches directly **[1]**. A loop can scan an array with a running total in constant extra space, avoiding a stack frame per item **[1]**.

## Algorithm Construction Drill

Write complete algorithms before opening the answers. `-1` is the null index. Unless stated otherwise, arrays and control variables below are global and already initialised. A failed operation must preserve the stored structure.

- Linked list: integer `Data[0:9]`, `NextPointer[0:9]`, `Start` and `Free`. The active list is in ascending order with unique values. Free nodes form a second chain using `NextPointer`; together both chains contain all ten positions.
- Binary search tree: records `Tree[0:9]`, each with integer `Key`, `Left`, `Right`; `Root` identifies the root. Keys are unique.
- Stack: integer `Stack[0:9]`. Here `Top` counts occupied slots and points to the next free slot when space remains. Initially `Top=0`.
- Circular queue: integer `Queue[0:9]`. Each index moves **downwards**, wrapping from 0 to 9. `Front` is the next removal position and `Rear` is the next insertion position. Initially `Front=0`, `Rear=0` and `Count=0`.

1. Write `FindList(Target : INTEGER) RETURNS INTEGER`, returning the matching node index or −1. **[5]**
2. Write `InsertList(BYVAL Item : INTEGER, BYREF Success : BOOLEAN)`. Preserve sorted order and allocate from the free list. Assume `Item` is absent. **[8]**
3. Write `DeleteList(BYVAL Target : INTEGER, BYREF Success : BOOLEAN)`. Handle absent, first, middle, last and only-node cases; return a removed node to the free list. **[8]**
4. Write `FindTree(Target : INTEGER) RETURNS INTEGER`, returning a matching index or −1. **[5]**
5. Write `Push` and `Pop` using the given stack representation. Both return success through a reference parameter; `Pop` also returns the removed item through a reference parameter. **[8]**
6. Write `Enqueue` and `Dequeue` using the circular queue representation. Handle full/empty cases, wrap both indexes, update `Count` and report success; `Dequeue` also returns an item. **[8]**

**Total: 42 marks**

### Algorithm Construction Drill Answers

1. Typed header/result **[1]**; start index **[1]**; safe traversal **[1]**; comparison and found return **[1]**; not-found return **[1]**.

```text
FUNCTION FindList(Target : INTEGER) RETURNS INTEGER
    DECLARE Current : INTEGER
    Current <- Start
    WHILE Current <> -1
        IF Data[Current] = Target THEN
            RETURN Current
        ENDIF
        Current <- NextPointer[Current]
    ENDWHILE
    RETURN -1
ENDFUNCTION
```

2. Rejects full structure without mutation **[1]**; follows ordered links to locate predecessor/successor **[2]**; takes a free node and advances `Free` **[2]**; stores data and successor **[1]**; updates `Start` or predecessor link **[1]**; success result **[1]**.

```text
PROCEDURE InsertList(BYVAL Item : INTEGER, BYREF Success : BOOLEAN)
    DECLARE Previous, Current, NewNode : INTEGER
    DECLARE PositionFound : BOOLEAN
    Success <- FALSE
    IF Free <> -1 THEN
        Previous <- -1
        Current <- Start
        PositionFound <- FALSE
        WHILE Current <> -1 AND PositionFound = FALSE
            IF Data[Current] > Item THEN
                PositionFound <- TRUE
            ELSE
                Previous <- Current
                Current <- NextPointer[Current]
            ENDIF
        ENDWHILE
        NewNode <- Free
        Free <- NextPointer[Free]
        Data[NewNode] <- Item
        NextPointer[NewNode] <- Current
        IF Previous = -1 THEN
            Start <- NewNode
        ELSE
            NextPointer[Previous] <- NewNode
        ENDIF
        Success <- TRUE
    ENDIF
ENDPROCEDURE
```

3. Initialises search and false result **[1]**; follows links with correct predecessor tracking and safe stopping **[2]**; absent case preserves structure **[1]**; unlinks first/only node **[1]**; unlinks other nodes **[1]**; returns node to free list **[1]**; success result **[1]**.

```text
PROCEDURE DeleteList(BYVAL Target : INTEGER, BYREF Success : BOOLEAN)
    DECLARE Previous, Current : INTEGER
    DECLARE Found : BOOLEAN
    Previous <- -1
    Current <- Start
    Found <- FALSE
    Success <- FALSE
    WHILE Current <> -1 AND Found = FALSE
        IF Data[Current] = Target THEN
            Found <- TRUE
        ELSE
            Previous <- Current
            Current <- NextPointer[Current]
        ENDIF
    ENDWHILE
    IF Found = TRUE THEN
        IF Previous = -1 THEN
            Start <- NextPointer[Current]
        ELSE
            NextPointer[Previous] <- NextPointer[Current]
        ENDIF
        NextPointer[Current] <- Free
        Free <- Current
        Success <- TRUE
    ENDIF
ENDPROCEDURE
```

4. Typed header and starts at root **[1]**. Checks for −1 before accessing each node, using a loop or recursion **[1]**. Returns the matching index **[1]**. Follows the correct child on a mismatch **[1]**. Returns −1 if absent **[1]**.

```text
FUNCTION FindTree(Target : INTEGER) RETURNS INTEGER
    DECLARE Current : INTEGER
    Current <- Root
    WHILE Current <> -1
        IF Tree[Current].Key = Target THEN
            RETURN Current
        ELSE
            IF Target < Tree[Current].Key THEN
                Current <- Tree[Current].Left
            ELSE
                Current <- Tree[Current].Right
            ENDIF
        ENDIF
    ENDWHILE
    RETURN -1
ENDFUNCTION
```

5. Push: full at 10 **[1]**, stores at the original next free position **[1]**, increases `Top` by one on success **[1]**, success contract **[1]**. Pop: empty at zero **[1]**, decreases `Top` by one on success **[1]**, returns the item from the original last occupied slot **[1]**, success contract **[1]**. Accept equivalent safe orders. For example, read `Stack[Top - 1]` before decrementing or `Stack[Top]` after decrementing.

```text
PROCEDURE Push(BYVAL Item : INTEGER, BYREF Success : BOOLEAN)
    Success <- FALSE
    IF Top < 10 THEN
        Stack[Top] <- Item
        Top <- Top + 1
        Success <- TRUE
    ENDIF
ENDPROCEDURE

PROCEDURE Pop(BYREF Item : INTEGER, BYREF Success : BOOLEAN)
    Success <- FALSE
    IF Top > 0 THEN
        Top <- Top - 1
        Item <- Stack[Top]
        Success <- TRUE
    ENDIF
ENDPROCEDURE
```

6. Enqueue: full detection/success contract **[1]**, stores at the current rear **[1]**, wraps rear downwards **[1]**, increments count **[1]**. Dequeue: empty detection/success contract **[1]**, retrieves front **[1]**, wraps front downwards **[1]**, decrements count **[1]**. On failure, the caller must not use `Item` as a returned result.

```text
PROCEDURE Enqueue(BYVAL Item : INTEGER, BYREF Success : BOOLEAN)
    Success <- FALSE
    IF Count < 10 THEN
        Queue[Rear] <- Item
        Rear <- (Rear + 9) MOD 10
        Count <- Count + 1
        Success <- TRUE
    ENDIF
ENDPROCEDURE

PROCEDURE Dequeue(BYREF Item : INTEGER, BYREF Success : BOOLEAN)
    Success <- FALSE
    IF Count > 0 THEN
        Item <- Queue[Front]
        Front <- (Front + 9) MOD 10
        Count <- Count - 1
        Success <- TRUE
    ENDIF
ENDPROCEDURE
```

Check the linked-list algorithms with an empty list, insertions before/between/after existing nodes, a full array, deletion of every position and an absent target. After each successful deletion, a later insertion must be able to reuse the released position. For this queue, the first two writes use slots 0 and 9. Fill all ten slots, remove two, enqueue two, then verify FIFO order across the wrap. For a tree, check empty, root, both branches and absent targets. Use the Java ADT examples to compare behaviour, and the two Paper 3 sets to practise complete algorithms under time pressure.

## Search and Sort Trace Drill

1. Trace a linear search for 31 in `[12, 18, 25, 31, 47]`, listing every index/value comparison. State the worst-case effect of doubling the item count. **[3]**
2. Trace a binary search for 31 in the same array, listing `low`, `high`, `mid` and the inspected value at each step. State the precondition and the worst-case effect of doubling the item count. **[5]**
3. Trace insertion sort on `[4, 2, 3, 1]`, showing the array after each insertion. Relate its work to initial order and item count. **[5]**
4. Trace ascending bubble sort on `[4, 2, 3, 1]`, showing the array after each complete pass and using an early-stop flag. Relate its work to initial order and item count. **[5]**

**Total: 18 marks**

### Search and Sort Trace Drill Answers

1. Comparisons are `(0,12)`, `(1,18)`, `(2,25)`, `(3,31)` and the result is index 3 **[2]**. Worst-case linear work is proportional to `n`, so doubling `n` approximately doubles the comparisons **[1]**. **[3]**
2. With indexes 0–4: `low=0, high=4, mid=2, value=25`; then `low=3, high=4, mid=3, value=31` **[2]**. Data must be sorted by the searched key **[1]**. Binary search halves the remaining interval each comparison, so doubling `n` adds about one worst-case comparison; time is `O(log n)` **[2]**. **[5]**
3. After inserting 2: `[2,4,3,1]`; after inserting 3: `[2,3,4,1]`; after inserting 1: `[1,2,3,4]` **[3]**. Already/nearly sorted input needs few shifts and can approach linear work **[1]**; reverse order causes many shifts and, as `n` grows, worst-case work is quadratic **[1]**. **[5]**
4. After pass 1: `[2,3,1,4]`; pass 2: `[2,1,3,4]`; pass 3: `[1,2,3,4]` **[3]**. An already sorted pass makes no swaps, so the flag permits early termination **[1]**; reverse order/increasing `n` leads to many comparisons and swaps, with quadratic worst-case work **[1]**. **[5]**

## Required Ideas and Exam Language

- State the algorithm's precondition, such as sorted data for binary search.
- For an ADT operation, name the affected pointer/index and the empty/full condition.
- Give a Big O class and link it to halving, one pass or nested passes.
- When tracing recursion, show calls and returned values during unwinding.
- In Java answers, use explicit types, bounds and defined error behaviour.

## Common Confusions

- [ ] I do not use binary search on unsorted data.
- [ ] I distinguish the ADT interface from its representation.
- [ ] I return deleted nodes to the free list.
- [ ] I describe graph vertices, edges, direction/weights where relevant, and justify using a graph for the scenario.
- [ ] I state time and auxiliary space separately.
- [ ] I include a reachable base case and progress towards it.
- [ ] I use pseudocode for language-neutral design and Java for executable implementation.

## Worked Examples

The four worked examples model trace evidence, pointer reasoning, complexity language and recursion unwinding. Rework each before reading its conclusion.

## 10-Mark Quick Check

1. State the precondition and worst-case time complexity of binary search. **[2]**
2. State the removal order of a stack and a queue. **[2]**
3. State what a dictionary stores and name one operation other than insertion. **[2]**
4. State the time complexity of two full nested loops and explain it. **[2]**
5. State the two requirements that make recursion terminate. **[2]**

**Total: 10 marks**

## Quick Check Answers

1. Data must be sorted **[1]**; worst case `O(log n)` **[1]**. **[2]**
2. Stack LIFO **[1]**; queue FIFO **[1]**. **[2]**
3. Key–value pairs with unique keys **[1]**; `find`/lookup or `delete` **[1]**. **[2]**
4. `O(n²)` **[1]** because the inner loop runs about `n` times for each outer iteration **[1]**. **[2]**
5. Reachable base case **[1]** and progress towards it **[1]**. **[2]**

## 20-Mark Exam Practice

An inventory program needs searching, sorting and several ADTs. Answer in pseudocode or precise algorithm steps unless Java is requested.

1. Write the essential comparison/update steps for:
   - **(a)** a linear search and a binary search, including the binary-search precondition **[2]**
   - **(b)** bubble sort and insertion sort **[2]**
2. For array or linked implementations, write the essential state changes below. For the stack and queue, use the conventions under Required operations in pseudocode or state a consistent alternative.
   - **(a)** push and pop on a stack **[2]**
   - **(b)** enqueue and dequeue on a circular queue **[2]**
   - **(c)** find, insert and delete on a linked list **[3]**
   - **(d)** find and insert in a binary search tree **[2]**
   - **(e)** dictionary lookup by key **[1]**
3. State two defining features of a graph and justify using one for a route network. **[2]**
4. Give the time complexity of linear search and binary search, and state one auxiliary-space cost that could differ between two algorithms. **[2]**
5. For a recursive binary tree node count, state the base case and recursive calls. Identify one item saved in a caller's stack frame and explain how it is used during unwinding. **[2]**

**Total: 20 marks**

<span id="20-marks-practice-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

### 20 Marks Practice Indicative Marking Points

1. **(a)** Linear search compares items in sequence until found/end **[1]**; binary search requires sorted data and compares the middle item before moving a bound **[1]**. **[2]**

   **(b)** Bubble sort compares and swaps adjacent out-of-order items over repeated passes **[1]**; insertion sort saves the next item, shifts larger prefix items and inserts into the gap **[1]**. **[2]**
2. **(a)** Push checks full, increments `Top` and stores; pop checks empty, returns the top item and decrements `Top` **[2]**.

   **(b)** If not full, advance `Rear` modulo capacity, store `Item` in `Queue[Rear]` and increment `Count` **[1]**. If not empty, read at `Front`, advance it modulo capacity and decrement `Count` **[1]**. **[2]**

   **(c)** Find follows links until a match or the end **[1]**. Insertion obtains a node and links it into the list **[1]**. Deletion redirects the previous link (or the head) past the target and releases the node **[1]**. For an array pool, take nodes from and return them to the free list. For dynamic nodes, allocate as needed and free removed nodes or let garbage collection reclaim them. **[3]**

   **(d)** Both operations compare keys and follow left for smaller/right for larger **[1]**; find ends at match/null, while insert attaches a new node at the null link **[1]**. **[2]**

   **(e)** Hash/find the key and return its associated value, using the representation's defined collision/search rule **[1]**.
3. Vertices represent items/places and edges represent connections **[1]**; a route network is naturally modelled because edges can store direct connections/weights and graph search can find a route **[1]**. **[2]**
4. Linear search `O(n)` and binary search `O(log n)` **[1]**; a valid separate space comparison, such as recursive linear search using `O(n)` call-stack space while iterative linear search uses `O(1)` auxiliary space **[1]**. **[2]**
5. A null node returns `0`. Otherwise count both smaller subtrees recursively **[1]**. Frames pop in reverse call order. For example, the caller saves its left count while counting the right subtree, then uses that local value in `1 + left + right` when it resumes **[1]**. Also accept a saved return address with an explanation of where execution resumes. **[2]**

## Final Revision Checklist

- [ ] I can express an algorithm in pseudocode before implementing it in Java.
- [ ] I can trace and compare required searches and sorts.
- [ ] I can implement stack, queue, linked-list and tree operations safely.
- [ ] I can describe the key features of a graph and justify its use for a given situation.
- [ ] I can justify time and auxiliary-space complexity.
- [ ] I can trace recursive calls and unwinding.
- [ ] I can test empty, boundary, duplicate and full-structure cases.
