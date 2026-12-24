# A2 9618 Paper 4 Practical Review — Set B

> **Original practice paper:** an independent second practical set written in Java. All scenarios, data and reference solutions are newly written.

**Syllabus:** 9618, examinations 2027–2029, Version 3

**Time:** 2 hours 30 minutes

**Total:** **75 marks**

**Language:** Java console mode

**Required evidence:** complete code, test input, expected result and actual result

Do not use a calculator. Work on a centre-provided offline computer without internet or email access. Complete every task in Java. Pseudocode may be used to plan before producing executable Java.

This set applies practical Sections 19–20 and contains no low-level or declarative programming tasks.

**Evidence for each question**

- Before starting, save an evidence document with your centre number, name and candidate number. For a practice run, use sample identifiers.
- After the main algorithm or classes, paste the program listing under the part number. Save again after file handling. Include any corrections in the final listing.
- Predict the four required results before running your tests. Paste labelled console screenshots showing the inputs and actual results. Compare each result with your prediction, record pass or fail and save after each stage. Keep failed runs with the corrected evidence.
- Each test is worth one mark for a reproducible input, a correct prediction and a matching observed result with a verdict. Use your own runs. Equivalent implementations are valid if they meet the stated interfaces and behaviour.

Use UTF-8 for text files, with one record per line and no header. Create your own short test files. Assume the data sets fit in memory and recursion depth is small.

## Question 1 — Race Result Processing [25]

Class `RaceResult` stores unique integer `runnerId` and a finite, positive real `finishTime`.

1. Write `bubbleSortResults(RaceResult[] results)` for ascending finish time. Shrink the unsorted region after each pass and stop early after a pass with no swaps. Do not use a library sort. **[7]**
2. Write `linearSearchRunner(RaceResult[] results, int runnerId)` to return a record or `null`. **[4]**
3. Write recursive `countFaster(RaceResult[] results, double limit, int index)`. Count times strictly below `limit` from zero-based `index` onwards. An index equal to the length gives zero. **[5]**
4. Write `loadResults(Path path)` to return the valid records in file order. Require exactly two fields `runnerId,finishTime`. Keep the first valid row per ID. Report and skip malformed rows, duplicate IDs and non-positive or non-finite times. Report an unreadable file and return an empty list. **[5]**
5. Produce four tests: already sorted times, reverse times, a search for both a present and a missing runner, and a file with malformed rows (including an extra empty field). In that file give one runner a zero time followed by two different positive times. Show which time is retained. Use IDs that are out of order when times are sorted. **[4]**

## Question 2 — Ticket Order Objects [26]

`Ticket` has a private code, event name and finite, non-negative base price. A rejected update must preserve the old price. `GroupTicket` stores a private group size of 2–8 and charges the base price per person with a 10% discount.

Use decimal arithmetic throughout the calculation. For a `double` input use `BigDecimal.valueOf(price)` as its decimal value. Multiply by the group size and exactly `0.90` for a group. Add the unrounded fees and round the **order total once** to two decimal places using `RoundingMode.HALF_UP` when saving. An equivalent exact decimal implementation is valid.

1. Implement `Ticket` with a constructor, getters, a validated setter and `exactFee()` returning the decimal fee. **[7]**
2. Implement `GroupTicket`, use `super`, validate size and override `exactFee()`. **[6]**
3. Implement `TicketOrder` with `addTicket()` and `exactTotal()`. Use polymorphism to sum the fees. **[5]**
4. Write `appendOrder(Path path, String customer, TicketOrder order)` to create or append to a text file. Write one `customer,total` line with a decimal point and two decimal places. If the unrounded total exceeds `BigDecimal.valueOf(Double.MAX_VALUE)`, report failure before opening the file. Assume a non-blank customer ID with no commas or line breaks. If the file already exists, assume it is empty or ends with a newline. Report success or failure to the caller and handle an `IOException`. **[4]**
5. Produce four tests: a basic ticket, both valid size boundaries with their fees in one test, rejection of both 1 and 9 in one test, and a mixed order saved twice. Start with a path that does not yet exist and check that both lines remain. **[4]**

## Question 3 — Search Tree Catalogue [24]

1. Implement `CatalogueNode` and `CatalogueTree`. Write iterative `insert(int id, String name)` and `find(int id)`. Assume names passed to `insert` are non-null, non-blank and contain no commas or line breaks. A duplicate ID updates its name. Return the matching name or `null` from `find`. **[10]**
2. Write recursive `inOrder(CatalogueNode node, List<String> output)` to append `id,name` strings in ascending ID order. **[5]**
3. Write `loadCatalogue(Path path, CatalogueTree tree)`. Read exactly two fields `id,name` per line. Require an integer ID and a non-blank name without commas. Report and skip malformed rows. Return the number of accepted rows, counting each update. On an unreadable file report the error, return zero and leave the tree unchanged. **[5]**
4. Produce four tests: empty search, root/left/right insertion with a search for each child, duplicate update and malformed rows (including a blank name and an extra empty field) followed by a valid row. **[4]**

<span id="mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

## Indicative Marking Points

<span id="question-1-mark-scheme-25" class="legacy-anchor" aria-hidden="true"></span>

### Question 1 Indicative Marking Points [25]

- Bubble sort: upper boundary **[1]**; swapped flag **[1]**; passes/termination **[1]**; correct inner bounds **[1]**; compares times **[1]**; swaps records **[1]**; shrinks boundary **[1]**. **[7]**
- Linear search: iterates records **[1]**; compares ID **[1]**; returns match **[1]**; returns `null` after failure **[1]**. **[4]**
- Recursion: parameters **[1]**; base case **[1]**; comparison **[1]**; progresses index **[1]**; combines count **[1]**. **[5]**
- Loader: resource-safe read **[1]**; checks exactly two fields including any trailing empty field and converts them **[1]**; finite positive time and first valid row per ID **[1]**; bad row reported/continued **[1]**; returns records in file order or reports an I/O failure and returns an empty list **[1]**. **[5]**
- Testing: four required matching tests. **[4]**

Run the standalone class below with Java 17. It creates its own test file and prints the four comparisons.

```java
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;

class Paper4BQuestion1 {
    static class RaceResult {
        private final int runnerId;
        private final double finishTime;
        RaceResult(int runnerId, double finishTime) {
            if (!Double.isFinite(finishTime) || finishTime <= 0)
                throw new IllegalArgumentException("time must be finite and positive");
            this.runnerId = runnerId;
            this.finishTime = finishTime;
        }
        int getRunnerId() { return runnerId; }
        double getFinishTime() { return finishTime; }
    }

    static void bubbleSortResults(RaceResult[] results) {
        int upper = results.length - 1;
        boolean swapped = true;
        while (upper > 0 && swapped) {
            swapped = false;
            for (int index = 0; index < upper; index++) {
                if (results[index].getFinishTime() > results[index + 1].getFinishTime()) {
                    RaceResult temp = results[index];
                    results[index] = results[index + 1];
                    results[index + 1] = temp;
                    swapped = true;
                }
            }
            upper--;
        }
    }

    static RaceResult linearSearchRunner(RaceResult[] results, int runnerId) {
        for (RaceResult result : results) if (result.getRunnerId() == runnerId) return result;
        return null;
    }

    static int countFaster(RaceResult[] results, double limit, int index) {
        if (index >= results.length) return 0;
        int current = results[index].getFinishTime() < limit ? 1 : 0;
        return current + countFaster(results, limit, index + 1);
    }

    static List<RaceResult> loadResults(Path path) {
        List<RaceResult> results = new ArrayList<>();
        java.util.Set<Integer> accepted = new java.util.HashSet<>();
        try {
            int lineNumber = 0;
            for (String line : Files.readAllLines(path)) {
                lineNumber++;
                try {
                    String[] f = line.split(",", -1);
                    if (f.length != 2) throw new IllegalArgumentException("two fields required");
                    RaceResult row = new RaceResult(Integer.parseInt(f[0]), Double.parseDouble(f[1]));
                    if (!accepted.add(row.getRunnerId()))
                        throw new IllegalArgumentException("duplicate runner ID");
                    results.add(row);
                } catch (IllegalArgumentException error) {
                    System.out.println("Line " + lineNumber + " rejected: " + error.getMessage());
                }
            }
        } catch (IOException error) { System.out.println("Result file could not be read: " + error.getMessage()); }
        return results;
    }

    static void check(String input, Object expected, Object actual) {
        boolean pass = java.util.Objects.equals(expected, actual);
        System.out.printf("%s | expected %s | actual %s | %s%n",
                input, expected, actual, pass ? "PASS" : "FAIL");
        if (!pass) throw new AssertionError(input);
    }

    public static void main(String[] args) throws IOException {
        RaceResult fast = new RaceResult(2, 20);
        RaceResult mid = new RaceResult(3, 30);
        RaceResult slow = new RaceResult(1, 40);
        RaceResult[] sorted = {fast, mid, slow};
        RaceResult[] reverse = {slow, mid, fast};
        bubbleSortResults(sorted);
        check("B1.1 ID/time: 2/20, 3/30, 1/40", List.of(2, 3, 1),
                java.util.Arrays.stream(sorted).map(RaceResult::getRunnerId).toList());
        bubbleSortResults(reverse);
        check("B1.2 ID/time: 1/40, 3/30, 2/20", List.of(2, 3, 1),
                java.util.Arrays.stream(reverse).map(RaceResult::getRunnerId).toList());
        RaceResult hit = linearSearchRunner(sorted, 1);
        check("B1.3 sorted results: find 1 and 4", true,
                hit != null && hit.getRunnerId() == 1 && hit.getFinishTime() == 40
                && linearSearchRunner(sorted, 4) == null);
        if (countFaster(sorted, 30, 0) != 1 || countFaster(sorted, 30, 3) != 0) throw new AssertionError();
        Path file = Files.createTempFile("race", ".csv");
        try {
            Files.writeString(file, "bad\n1,NaN\n2,Infinity\n3,14,\n1,0\n1,12.5\n1,13\n");
            List<RaceResult> rows = loadResults(file);
            check("B1.4 bad / 1,NaN / 2,Infinity / 3,14, / 1,0 / 1,12.5 / 1,13", List.of("1,12.5"),
                    rows.stream().map(r -> r.getRunnerId() + "," + r.getFinishTime()).toList());
            Files.writeString(file, "7,-2\n7,2\n");
            rows = loadResults(file);
            if (rows.size() != 1 || rows.get(0).getRunnerId() != 7 || rows.get(0).getFinishTime() != 2)
                throw new AssertionError("first valid time");
        } finally {
            Files.deleteIfExists(file);
        }
    }
}
```

<span id="question-2-mark-scheme-26" class="legacy-anchor" aria-hidden="true"></span>

### Question 2 Indicative Marking Points [26]

- `Ticket`: class/constructor **[1]**; private fields **[1]**; initialisation **[1]**; setter used **[1]**; getters **[1]**; rejects negative and non-finite prices without changing the stored price **[1]**; exact decimal fee **[1]**. **[7]**
- `GroupTicket`: inheritance **[1]**; constructor **[1]**; super call **[1]**; private size **[1]**; inclusive validation **[1]**; overridden fee applies the exact discount without rounding **[1]**. **[6]**
- `TicketOrder`: constructor/collection **[2]**; add **[1]**; sums all unrounded decimal amounts **[1]**; polymorphic fee call **[1]**. **[5]**
- Append: checks the limit before opening and supports both creation and appending without loss **[1]**, writes the two fields with a single HALF_UP rounding of the total to two places **[1]**, handles `IOException` **[1]**, reports success or failure to the caller via a Boolean or equivalent status **[1]**. **[4]**
- Testing: four required matching tests. **[4]**

For example, `0.09 × 5 × 0.90` and `0.15 × 3 × 0.90` each cost `0.405`. Either ticket alone saves as `0.41`. Together they save as `0.81` because you round only after adding both fees.

Run the standalone class below with Java 17. It creates its own test file and prints the four comparisons.

```java
import java.io.BufferedWriter;
import java.io.IOException;
import java.math.BigDecimal;
import java.math.RoundingMode;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardOpenOption;
import java.util.ArrayList;
import java.util.List;

class Paper4BQuestion2 {
    static class Ticket {
        private final String code;
        private final String eventName;
        private double basePrice;
        Ticket(String code, String eventName, double basePrice) {
            this.code = code; this.eventName = eventName; setBasePrice(basePrice);
        }
        String getCode() { return code; }
        String getEventName() { return eventName; }
        double getBasePrice() { return basePrice; }
        void setBasePrice(double value) {
            if (!Double.isFinite(value) || value < 0)
                throw new IllegalArgumentException("price must be finite and non-negative");
            basePrice = value;
        }
        BigDecimal exactFee() { return BigDecimal.valueOf(basePrice); }
        // Optional numeric preview. Use exactFee() for all calculations.
        double calculateFee() { return exactFee().doubleValue(); }
    }

    static class GroupTicket extends Ticket {
        private final int groupSize;
        GroupTicket(String code, String event, double price, int groupSize) {
            super(code, event, price);
            if (groupSize < 2 || groupSize > 8) throw new IllegalArgumentException("group size 2 to 8");
            this.groupSize = groupSize;
        }
        int getGroupSize() { return groupSize; }
        @Override BigDecimal exactFee() {
            return super.exactFee().multiply(BigDecimal.valueOf(groupSize))
                    .multiply(new BigDecimal("0.90"));
        }
    }

    static class TicketOrder {
        private final List<Ticket> tickets = new ArrayList<>();
        void addTicket(Ticket ticket) { tickets.add(ticket); }
        BigDecimal exactTotal() {
            BigDecimal total = BigDecimal.ZERO;
            for (Ticket ticket : tickets) total = total.add(ticket.exactFee());
            return total;
        }
        double totalFee() { return exactTotal().doubleValue(); } // optional preview
    }

    static boolean appendOrder(Path path, String customer, TicketOrder order) {
        BigDecimal total = order.exactTotal();
        if (total.compareTo(BigDecimal.valueOf(Double.MAX_VALUE)) > 0) return false;
        try (BufferedWriter writer = Files.newBufferedWriter(path,
                StandardOpenOption.CREATE, StandardOpenOption.APPEND)) {
            writer.write(customer + "," + total.setScale(2, RoundingMode.HALF_UP).toPlainString());
            writer.newLine(); return true;
        } catch (IOException error) {
            System.out.println("Order could not be saved: " + error.getMessage()); return false;
        }
    }

    static void check(String input, Object expected, Object actual) {
        boolean pass = java.util.Objects.equals(expected, actual);
        System.out.printf("%s | expected %s | actual %s | %s%n",
                input, expected, actual, pass ? "PASS" : "FAIL");
        if (!pass) throw new AssertionError(input);
    }

    public static void main(String[] args) throws IOException {
        Ticket basic = new Ticket("T1", "Talk", 15);
        check("B2.1 basic 15", 15.0, basic.calculateFee());
        Ticket free = new Ticket("F", "Open day", 0);
        if (free.exactFee().signum() != 0) throw new AssertionError("free ticket");
        GroupTicket low = new GroupTicket("L", "Lab", 10, 2);
        GroupTicket high = new GroupTicket("H", "Lab", 10, 8);
        check("B2.2 price 10, sizes 2 and 8", List.of(18.0, 72.0),
                List.of(low.calculateFee(), high.calculateFee()));
        List<Integer> rejected = new ArrayList<>();
        for (int size : new int[]{1, 9}) {
            try { new GroupTicket("X", "Lab", 10, size); }
            catch (IllegalArgumentException expected) { rejected.add(size); }
        }
        check("B2.3 sizes 1 and 9 rejected", List.of(1, 9), rejected);
        for (double invalid : new double[]{-1, Double.NaN, Double.POSITIVE_INFINITY}) {
            try { basic.setBasePrice(invalid); throw new AssertionError(); }
            catch (IllegalArgumentException expected) { }
        }
        TicketOrder order = new TicketOrder();
        order.addTicket(basic);
        order.addTicket(low);
        order.addTicket(high);
        Path directory = Files.createTempDirectory("orders-");
        Path file = directory.resolve("orders.csv");
        try {
            if (!appendOrder(file, "C1", order) || !appendOrder(file, "C2", order)) throw new AssertionError();
            GroupTicket large = new GroupTicket("G", "Lab", 9.5e307, 2);
            if (!Double.isFinite(large.calculateFee())) throw new AssertionError();
            TicketOrder overflow = new TicketOrder();
            overflow.addTicket(large);
            overflow.addTicket(large);
            if (appendOrder(file, "C3", overflow)) throw new AssertionError();
            check("B2.4 create C1 then append C2, both 15 + 18 + 72", List.of("C1,105.00", "C2,105.00"),
                    Files.readAllLines(file));

            // Both fees are exactly 0.405. Rounding each ticket would overcharge.
            TicketOrder halves = new TicketOrder();
            halves.addTicket(new GroupTicket("A", "Talk", 0.09, 5));
            if (!appendOrder(file, "C4", halves)) throw new AssertionError();
            halves.addTicket(new GroupTicket("B", "Talk", 0.15, 3));
            if (!appendOrder(file, "C5", halves)) throw new AssertionError();
            if (!Files.readAllLines(file).equals(
                    List.of("C1,105.00", "C2,105.00", "C4,0.41", "C5,0.81")))
                throw new AssertionError("round the order once");
        } finally {
            Files.deleteIfExists(file);
            Files.delete(directory);
        }
    }
}
```

<span id="question-3-mark-scheme-24" class="legacy-anchor" aria-hidden="true"></span>

### Question 3 Indicative Marking Points [24]

- Tree: node fields **[2]**; empty root **[1]**; empty insertion **[1]**; iterative comparison **[2]**; attaches child **[1]**; duplicate update **[1]**; ordered find **[1]**; returns name/null **[1]**. **[10]**
- In-order: parameters **[1]**; null base **[1]**; left **[1]**; current append **[1]**; right **[1]**. **[5]**
- Loader: reads and counts accepted rows including updates **[1]**; requires exactly two fields, counts trailing empty fields and rejects blank names **[1]**; converts/inserts **[1]**; per-row error continues **[1]**; returns that count on success or reports an I/O failure, returns zero and leaves the tree unchanged **[1]**. **[5]**
- Testing: four required matching tests. **[4]**

Run the standalone class below with Java 17. It creates its own test file and prints the four comparisons.

```java
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;

class Paper4BQuestion3 {
    static class CatalogueNode {
        int id; String name; CatalogueNode left, right;
        CatalogueNode(int id, String name) { this.id = id; this.name = name; }
    }

    static class CatalogueTree {
        CatalogueNode root;
        void insert(int id, String name) {
            if (root == null) { root = new CatalogueNode(id, name); return; }
            CatalogueNode current = root;
            while (true) {
                if (id == current.id) { current.name = name; return; }
                if (id < current.id) {
                    if (current.left == null) { current.left = new CatalogueNode(id, name); return; }
                    current = current.left;
                } else {
                    if (current.right == null) { current.right = new CatalogueNode(id, name); return; }
                    current = current.right;
                }
            }
        }
        String find(int id) {
            CatalogueNode current = root;
            while (current != null) {
                if (id == current.id) return current.name;
                current = id < current.id ? current.left : current.right;
            }
            return null;
        }
    }

    static void inOrder(CatalogueNode node, List<String> output) {
        if (node == null) return;
        inOrder(node.left, output); output.add(node.id + "," + node.name); inOrder(node.right, output);
    }

    static int loadCatalogue(Path path, CatalogueTree tree) {
        int loaded = 0;
        try {
            for (String line : Files.readAllLines(path)) {
                try {
                    String[] f = line.split(",", -1);
                    if (f.length != 2 || f[1].isBlank()) throw new IllegalArgumentException();
                    tree.insert(Integer.parseInt(f[0]), f[1]); loaded++;
                } catch (IllegalArgumentException error) { System.out.println("Record skipped"); }
            }
        } catch (IOException error) { System.out.println("Catalogue could not be read: " + error.getMessage()); }
        return loaded;
    }

    static void check(String input, Object expected, Object actual) {
        boolean pass = java.util.Objects.equals(expected, actual);
        System.out.printf("%s | expected %s | actual %s | %s%n",
                input, expected, actual, pass ? "PASS" : "FAIL");
        if (!pass) throw new AssertionError(input);
    }

    public static void main(String[] args) throws IOException {
        CatalogueTree tree = new CatalogueTree();
        check("B3.1 empty find 20", null, tree.find(20));
        tree.insert(20, "Root");
        tree.insert(10, "Left");
        tree.insert(30, "Right");
        List<String> output = new ArrayList<>();
        inOrder(tree.root, output);
        check("B3.2 insert 20,10,30 then traverse and find 10/30",
                "[10,Left, 20,Root, 30,Right]:Left/Right",
                output + ":" + tree.find(10) + "/" + tree.find(30));
        tree.insert(10, "Updated");
        output.clear();
        inOrder(tree.root, output);
        check("B3.3 update 10", List.of("10,Updated", "20,Root", "30,Right"), output);
        tree.insert(20, "Revised");
        if (!"Revised".equals(tree.find(20)) || !"Updated".equals(tree.find(10))
                || !"Right".equals(tree.find(30))) throw new AssertionError("root update lost a child");
        Path file = Files.createTempFile("catalogue", ".csv");
        try {
            Files.writeString(file, "bad\n7,\t\n8,Extra,\n9,Valid\n9,New\n");
            int loaded = loadCatalogue(file, tree);
            check("B3.4 bad / 7,tab / 8,Extra, / 9,Valid / 9,New", "2:null:null:New",
                    loaded + ":" + tree.find(7) + ":" + tree.find(8) + ":" + tree.find(9));
        } finally {
            Files.deleteIfExists(file);
        }
    }
}
```

## Final Check

- [ ] Every task was implemented and run in Java console mode.
- [ ] Pseudocode planning was translated into complete Java with explicit types.
- [ ] Algorithms were implemented without library replacements.
- [ ] Exception paths were tested rather than only described.
- [ ] Each saved evidence section contains the code and four tests with input, expected result, actual result and verdict.
- [ ] Question totals are 25 + 26 + 24 = 75 marks.
