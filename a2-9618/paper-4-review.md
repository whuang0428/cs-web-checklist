# A2 9618 Paper 4 Practical Review — Set A

> **Original practice paper:** independently written Java practical work for Sections 19–20.

**Syllabus:** 9618, examinations 2027–2029, Version 3

**Time:** 2 hours 30 minutes

**Total:** **75 marks**

**Language used in this practice:** Java console mode

**Required evidence:** complete program code and evidence of testing: test data, expected result and actual result

Do not use a calculator. Work on a centre-provided offline computer without internet or email access. Complete every task in Java. You may plan in pseudocode. Submit executable Java with evidence of the results.

This set contains no low-level or declarative programming tasks because Paper 4 excludes them.

**Evidence for each question**

- Before starting, save an evidence document with your centre number, name and candidate number. For a practice run, use sample identifiers.
- After the main algorithm or classes, paste the program listing under the part number. Save again after file handling. Include any corrections in the final listing.
- Predict the four required results before running your tests. Paste labelled console screenshots showing the inputs and actual results. Compare each result with your prediction, record pass or fail and save after each stage. Keep failed runs with the corrected evidence.
- Each test is worth one mark for a reproducible input, a correct prediction and a matching observed result with a verdict. Use your own runs. Equivalent implementations are valid if they meet the stated interfaces and behaviour.

Use UTF-8 for text files, with one record per line and no header. Create your own short test files. Assume the data sets fit in memory and recursion depth is small. In Questions 1 and 2, assume each intermediate sum and the final total fit in a finite Java `double`. The reference programs also detect overflow outside this range.

## Question 1 — Delivery Algorithms [24]

Class `Delivery` stores a unique integer `id`, integer `zone` and finite real `weight`. Assume IDs are unique in the input.

1. Write `insertionSortDeliveries(Delivery[] data)` to sort ascending by `id`. Implement insertion sort; do not use a library sort. **[7]**
2. Write `binarySearchDelivery(Delivery[] data, int target)` on the sorted array. Return the zero-based target index or `-1` if absent. **[5]**
3. Write recursive `totalWeight(Delivery[] data, int index)` to total weights from `index` onwards. Start at any index from 0 to the array length. An empty suffix has weight zero. **[4]**
4. Write `loadDeliveries(Path path)` to return a list of deliveries in file order. Require exactly three fields `id,zone,weight`. Report and skip rows with the wrong field count, invalid numbers or non-finite weight. Report an unreadable file and return an empty list. **[4]**
5. Produce four tests with expected and actual results: reverse order, successful searches for both the first and last IDs in a sorted array of at least three records, search failure and a file containing a bad number, an extra empty field on another row and then a valid row. **[4]**

## Question 2 — Course Booking Objects [27]

`Course` has private ID, title and finite, non-negative base fee. Reject an invalid fee without changing the stored value. `Workshop` is a `Course` with positive practical hours and charges base fee plus `4.50` per practical hour. `Booking` contains courses and totals them polymorphically.

1. Implement `Course` with constructor, getters, validated setter and `calculateFee()`. **[8]**
2. Implement subclass `Workshop`, use the superclass constructor, validate hours and override `calculateFee()`. **[6]**
3. Implement `Booking` containment with `addCourse()` and polymorphic `totalFee()`. **[4]**
4. Write `saveCourses(Path, List<Course>)` and `loadCourses(Path)` using a type marker and specific exception handling. Preserve text containing commas, quotes and line breaks. Use a binary file: format identifier, record count, then each record's type, ID, title, base fee and (for a workshop) hours. Use `writeUTF`/`readUTF` for `COURSES1`, the type (`COURSE` or `WORKSHOP`), ID and title. Use `int` for the count and hours, and `double` for fees. IDs and titles have Java string lengths of 1–1000. Signal failure for invalid data, unknown markers, truncation or trailing bytes. Never return a partial list. **[5]**
5. Produce four tests: normal course, workshop, rejected negative fee and mixed booking total. While developing part 4, round-trip titles with punctuation and check rejection of a wrong format identifier followed by a complete zero count, a truncated record and an extra byte after a valid file. **[4]**

## Question 3 — Clinic Queue and Direct Lookup [24]

1. Implement fixed-capacity circular class `CircularQueue<T>` with `enqueue`, `dequeue` and `isFull`. Use front, rear and count. Assume positive capacity and non-null items. Report a failed enqueue when full without changing the queue. Signal an empty dequeue without changing it. State your return conventions. **[8]**
2. Write `loadPatients(Path, CircularQueue<String>)` to enqueue each valid `patientID,name` line unchanged. Require exactly two fields, an integer ID and a non-blank name. Report and skip bad rows. Stop reading when full. Report an I/O failure. Return the number successfully added, including any added before a read failure. **[6]**
3. Implement a dictionary `PatientTable` mapping integer IDs to names using modulo hashing and bounded linear probing for `insert` and `find`. Assume positive capacity. Reject null or blank names without changing the table. Update a matching ID even when full and reject a new ID when full. Implement `remove(int id)`, returning whether the ID was present. Keep later collisions reachable and reuse a removed slot only after checking for a matching ID farther along the probe sequence. **[6]**
4. Produce four tests. Check queue overflow and empty dequeue. For the third test insert IDs 5, 8 and 11 in that order into a table of size 3, then change the name for 8 and retrieve all three names. Delete 8, check IDs 8 and 11, try deleting 8 again and reinsert it. For the fourth, look up missing ID 14 in the full table, remove 5, update 11, insert 14 and show that 5 is absent and all three remaining names are correct. **[4]**

<span id="mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

## Indicative Marking Points

<span id="question-1-mark-scheme-24" class="legacy-anchor" aria-hidden="true"></span>

### Question 1 Indicative Marking Points [24]

- Insertion sort: outer loop and saved record **[2]**; correct shifting condition **[2]**; shifts whole records **[1]**; inserts saved record **[1]**; all bounds correct **[1]**. **[7]**
- Binary search: low/high **[1]**; valid loop/middle **[1]**; equality return **[1]**; correct half selected **[1]**; failure returns `-1` **[1]**. **[5]**
- Recursion: parameters **[1]**; base case **[1]**; progressing call **[1]**; combines current weight **[1]**. **[4]**
- Loader: resource-safe reading **[1]**; requires exactly three fields including any trailing empty fields in the count, converts them and checks finite weight **[1]**; reports and continues after bad row **[1]**; returns records in file order or reports an I/O failure and returns an empty list **[1]**. **[4]**
- Testing: one mark for each required input with matching expected and actual result. **[4]**

Run the standalone class below with Java 17. Each numbered output line shows input, expected result, actual result and verdict. The program creates its own test files.

```java
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

class Paper4AQuestion1 {
    static class Delivery {
        private final int id;
        private final int zone;
        private final double weight;
        Delivery(int id, int zone, double weight) {
            if (!Double.isFinite(weight)) throw new IllegalArgumentException("non-finite weight");
            this.id = id; this.zone = zone; this.weight = weight;
        }
        int getId() { return id; }
        int getZone() { return zone; }
        double getWeight() { return weight; }
    }

    static void insertionSortDeliveries(Delivery[] data) {
        for (int current = 1; current < data.length; current++) {
            Delivery item = data[current];
            int position = current - 1;
            while (position >= 0 && data[position].getId() > item.getId()) {
                data[position + 1] = data[position];
                position--;
            }
            data[position + 1] = item;
        }
    }

    static int binarySearchDelivery(Delivery[] data, int target) {
        int low = 0, high = data.length - 1;
        while (low <= high) {
            int middle = low + (high - low) / 2;
            if (data[middle].getId() == target) return middle;
            if (data[middle].getId() < target) low = middle + 1;
            else high = middle - 1;
        }
        return -1;
    }

    static double totalWeight(Delivery[] data, int index) {
        if (index >= data.length) return 0;
        double total = data[index].getWeight() + totalWeight(data, index + 1);
        if (!Double.isFinite(total)) throw new ArithmeticException("weight total out of range");
        return total;
    }

    static List<Delivery> loadDeliveries(Path path) {
        List<Delivery> deliveries = new ArrayList<>();
        try {
            int lineNumber = 0;
            for (String line : Files.readAllLines(path)) {
                lineNumber++;
                try {
                    String[] fields = line.split(",", -1);
                    if (fields.length != 3) throw new IllegalArgumentException("three fields required");
                    deliveries.add(new Delivery(Integer.parseInt(fields[0]),
                            Integer.parseInt(fields[1]), Double.parseDouble(fields[2])));
                } catch (IllegalArgumentException error) {
                    System.out.println("Line " + lineNumber + " rejected: " + error.getMessage());
                }
            }
        } catch (IOException error) {
            System.out.println("Delivery file could not be read: " + error.getMessage());
        }
        return deliveries;
    }

    static void check(String input, Object expected, Object actual) {
        boolean pass = java.util.Objects.equals(expected, actual);
        System.out.printf("%s | expected %s | actual %s | %s%n",
                input, expected, actual, pass ? "PASS" : "FAIL");
        if (!pass) throw new AssertionError(input);
    }

    public static void main(String[] args) throws IOException {
        Delivery[] data = {new Delivery(5, 1, 2), new Delivery(3, 2, 5), new Delivery(1, 1, 8)};
        insertionSortDeliveries(data);
        check("A1.1 reverse IDs 5,3,1", "[1, 3, 5]",
                Arrays.toString(Arrays.stream(data).mapToInt(Delivery::getId).toArray()));
        check("A1.2 find 1 and 5", List.of(0, 2),
                List.of(binarySearchDelivery(data, 1), binarySearchDelivery(data, 5)));
        check("A1.3 find 4", -1, binarySearchDelivery(data, 4));
        // Here sorting by decreasing weight would reverse the correct ID order.
        Delivery[] byId = {new Delivery(1, 1, 1), new Delivery(2, 1, 2)};
        insertionSortDeliveries(byId);
        if (byId[0].getId() != 1 || byId[1].getId() != 2) throw new AssertionError("sort key");
        if (totalWeight(data, 1) != 7 || totalWeight(data, 3) != 0) throw new AssertionError();
        Delivery[] huge = {new Delivery(1, 1, 1e308), new Delivery(2, 1, 1e308)};
        try { totalWeight(huge, 0); throw new AssertionError(); }
        catch (ArithmeticException expected) { }
        Path file = Files.createTempFile("deliveries", ".csv");
        try {
            Files.writeString(file, "bad,1,1\n18,2,1.5,\n22,3,1.5\n");
            List<Delivery> rows = loadDeliveries(file);
            check("A1.4 bad,1,1 / 18,2,1.5, / 22,3,1.5 (IDs)", List.of(22),
                    rows.stream().map(Delivery::getId).toList());
        } finally {
            Files.deleteIfExists(file);
        }
    }
}
```

<span id="question-2-mark-scheme-27" class="legacy-anchor" aria-hidden="true"></span>

### Question 2 Indicative Marking Points [27]

- `Course`: class/three private fields **[2]**; constructor uses validation **[2]**; getters **[1]**; setter rejects negative and non-finite fees **[1]** and preserves the previous value on failure **[1]**; fee method **[1]**. **[8]**
- `Workshop`: inheritance/constructor/super call **[3]**; positive hours **[1]**; override **[1]**; correct fee **[1]**. **[6]**
- `Booking`: collection containment **[1]**; add **[1]**; accumulates and returns the fees of all courses, or zero for an empty booking **[1]**; shared method call without type test **[1]**. **[4]**
- Files: writes header and count **[1]**, then correctly typed records **[1]**. Restores the original text and subtypes **[1]**. Rejects malformed, incomplete or extra data without returning partial results **[1]**. Handles specific file or record exceptions **[1]**. **[5]**
- Testing: four required matching tests. **[4]**

Run the standalone class below with Java 17. Each numbered output line shows input, expected result, actual result and verdict. The program creates its own test files.

```java
import java.io.DataInputStream;
import java.io.DataOutputStream;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;

class Paper4AQuestion2 {
    static class Course {
        private final String id;
        private final String title;
        private double baseFee;
        Course(String id, String title, double baseFee) {
            if (id == null || title == null || id.isEmpty() || title.isEmpty()
                    || id.length() > 1000 || title.length() > 1000)
                throw new IllegalArgumentException("ID/title length must be 1–1000");
            this.id = id; this.title = title; setBaseFee(baseFee);
        }
        String getId() { return id; }
        String getTitle() { return title; }
        double getBaseFee() { return baseFee; }
        void setBaseFee(double value) {
            if (!Double.isFinite(value) || value < 0)
                throw new IllegalArgumentException("fee must be finite and non-negative");
            baseFee = value;
        }
        double calculateFee() { return baseFee; }
    }

    static class Workshop extends Course {
        private final int practicalHours;
        Workshop(String id, String title, double fee, int hours) {
            super(id, title, fee);
            if (hours <= 0) throw new IllegalArgumentException("hours must be positive");
            practicalHours = hours;
        }
        int getPracticalHours() { return practicalHours; }
        @Override double calculateFee() { return getBaseFee() + practicalHours * 4.50; }
    }

    static class Booking {
        private final List<Course> courses = new ArrayList<>();
        void addCourse(Course course) { courses.add(course); }
        double totalFee() {
            double total = 0;
            for (Course course : courses) total += course.calculateFee();
            if (!Double.isFinite(total)) throw new ArithmeticException("fee total out of range");
            return total;
        }
    }

    static void saveCourses(Path path, List<Course> courses) throws IOException {
        try (DataOutputStream writer = new DataOutputStream(Files.newOutputStream(path))) {
            writer.writeUTF("COURSES1");
            writer.writeInt(courses.size());
            for (Course course : courses) {
                writer.writeUTF(course instanceof Workshop ? "WORKSHOP" : "COURSE");
                writer.writeUTF(course.getId());
                writer.writeUTF(course.getTitle());
                writer.writeDouble(course.getBaseFee());
                if (course instanceof Workshop) {
                    Workshop workshop = (Workshop) course;
                    writer.writeInt(workshop.getPracticalHours());
                }
            }
        }
    }

    static List<Course> loadCourses(Path path) throws IOException {
        List<Course> courses = new ArrayList<>();
        try (DataInputStream reader = new DataInputStream(Files.newInputStream(path))) {
            if (!reader.readUTF().equals("COURSES1")) throw new IOException("unknown format");
            int count = reader.readInt();
            if (count < 0) throw new IOException("negative record count");
            for (int index = 0; index < count; index++) {
                String type = reader.readUTF();
                String id = reader.readUTF();
                String title = reader.readUTF();
                double fee = reader.readDouble();
                if (type.equals("COURSE")) courses.add(new Course(id, title, fee));
                else if (type.equals("WORKSHOP"))
                    courses.add(new Workshop(id, title, fee, reader.readInt()));
                else throw new IOException("unknown record type");
            }
            if (reader.read() != -1) throw new IOException("unexpected trailing data");
        } catch (IllegalArgumentException error) {
            throw new IOException("invalid course data", error);
        }
        return courses;
    }

    static void check(String input, Object expected, Object actual) {
        boolean pass = java.util.Objects.equals(expected, actual);
        System.out.printf("%s | expected %s | actual %s | %s%n",
                input, expected, actual, pass ? "PASS" : "FAIL");
        if (!pass) throw new AssertionError(input);
    }

    public static void main(String[] args) {
        Course course = new Course("C1", "Writing", 20);
        Workshop workshop = new Workshop("W1", "Robotics", 30, 4);
        Booking booking = new Booking(); booking.addCourse(course); booking.addCourse(workshop);
        check("A2.1 course 20", 20.0, course.calculateFee());
        check("A2.2 workshop 30 plus 4 hours", 48.0, workshop.calculateFee());
        boolean rejected = false;
        try { course.setBaseFee(-1); }
        catch (IllegalArgumentException expected) { rejected = true; }
        check("A2.3 set -1, rejected and still 20", true, rejected && course.getBaseFee() == 20);
        check("A2.4 mixed course and workshop", 68.0, booking.totalFee());
        Booking huge = new Booking();
        huge.addCourse(new Course("C2", "Art", 1e308));
        huge.addCourse(new Course("C3", "Maths", 1e308));
        try { huge.totalFee(); throw new AssertionError(); }
        catch (ArithmeticException expected) { }
        // A caller catches the specific file exception. It never treats failure as an empty file.
        try {
            Path directory = Files.createTempDirectory("course-test-");
            Path file = directory.resolve("courses.dat");
            try {
                String title = "Robotics, \"Level 1\"\n机器人";
                List<Course> original = List.of(new Course("C,1", title, 0),
                        new Workshop("W1", title, 30, 4));
                saveCourses(file, original);
                List<Course> loaded = loadCourses(file);
                if (loaded.size() != 2 || !loaded.get(0).getId().equals("C,1")
                        || !loaded.get(0).getTitle().equals(title)
                        || !loaded.get(1).getTitle().equals(title)
                        || !(loaded.get(1) instanceof Workshop)
                        || loaded.get(0).calculateFee() != 0
                        || loaded.get(1).calculateFee() != 48) throw new AssertionError();
                byte[] complete = Files.readAllBytes(file);
                Files.write(file, java.util.Arrays.copyOf(complete, complete.length - 1));
                try { loadCourses(file); throw new AssertionError("truncation accepted"); }
                catch (IOException expected) { }
                // Supply a valid zero count so a missing count cannot mask a bad header.
                try (DataOutputStream writer = new DataOutputStream(Files.newOutputStream(file))) {
                    writer.writeUTF("X");
                    writer.writeInt(0);
                }
                try { loadCourses(file); throw new AssertionError("bad format accepted"); }
                catch (IOException expected) { }
                // Keep every field valid except the type marker.
                try (DataOutputStream writer = new DataOutputStream(Files.newOutputStream(file))) {
                    writer.writeUTF("COURSES1");
                    writer.writeInt(1);
                    writer.writeUTF("UNKNOWN");
                    writer.writeUTF("C1");
                    writer.writeUTF("Writing");
                    writer.writeDouble(20);
                }
                try { loadCourses(file); throw new AssertionError("unknown type accepted"); }
                catch (IOException expected) { }
                saveCourses(file, List.of());
                if (!loadCourses(file).isEmpty()) throw new AssertionError();
                Files.write(file, new byte[]{42}, java.nio.file.StandardOpenOption.APPEND);
                try { loadCourses(file); throw new AssertionError("extra byte accepted"); }
                catch (IOException expected) { }
                try { loadCourses(directory.resolve("missing.dat")); throw new AssertionError(); }
                catch (java.nio.file.NoSuchFileException | java.io.FileNotFoundException expected) { }
            } finally {
                Files.deleteIfExists(file);
                Files.delete(directory);
            }
        } catch (IOException error) {
            throw new AssertionError("File test failed", error);
        }
    }
}
```

<span id="question-3-mark-scheme-24" class="legacy-anchor" aria-hidden="true"></span>

### Question 3 Indicative Marking Points [24]

- Queue: fixed-capacity circular storage, such as an array or a ring of preallocated nodes **[1]**. Correct initial state **[1]**. Detects full and signals failure without changing the queue **[1]**. Stores the item, advances rear with wraparound and increments count **[2]**. Signals empty without changing the queue **[1]**. Retrieves the item, advances front with wraparound and decrements count **[2]**. **[8]**
- Loader: reads records **[1]**; requires exactly two fields, counting any trailing empty field **[1]**; validates numeric ID/name **[1]**; enqueues each valid line unchanged and returns the count **[1]**; stops when full and reports bad rows **[1]**; reports an I/O failure and returns the number already added **[1]**. **[6]**
- Hash table: modulo hashing with bounded wraparound **[1]**, rejects invalid names and new IDs when full without mutation **[1]**, updates an existing ID even when full **[1]**, removes only a matching ID and reports success or failure **[1]**, finds later collisions across a deletion and distinguishes a miss **[1]**, reuses a deleted slot without duplicating an existing ID **[1]**. **[6]**
- Testing: one mark per complete test. The third must show the update, deletion of a displaced key, continued access to 11, failed repeat deletion and reinsertion. The fourth must show both the full-table miss and the correct state after deletion, update and reuse. **[4]**

Run the standalone class below with Java 17. Each numbered output line shows input, expected result, actual result and verdict. The program creates its own test files.

```java
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;

class Paper4AQuestion3 {
    static class CircularQueue<T> {
        private final Object[] data;
        private int front, rear, count;
        CircularQueue(int capacity) {
            if (capacity <= 0) throw new IllegalArgumentException("capacity");
            data = new Object[capacity];
        }
        boolean enqueue(T item) {
            if (isFull()) return false;
            data[rear] = item; rear = (rear + 1) % data.length; count++; return true;
        }
        @SuppressWarnings("unchecked") T dequeue() {
            if (count == 0) return null;
            T item = (T) data[front]; data[front] = null;
            front = (front + 1) % data.length; count--; return item;
        }
        boolean isFull() { return count == data.length; }
    }

    static int loadPatients(Path path, CircularQueue<String> queue) {
        int added = 0;
        if (queue.isFull()) return 0;
        try (java.io.BufferedReader input = Files.newBufferedReader(path)) {
            String line;
            while (!queue.isFull() && (line = input.readLine()) != null) {
                try {
                    String[] f = line.split(",", -1);
                    if (f.length != 2 || f[1].isBlank()) throw new IllegalArgumentException();
                    Integer.parseInt(f[0]);
                    if (queue.enqueue(line)) added++;
                } catch (IllegalArgumentException error) { System.out.println("Patient skipped"); }
            }
        } catch (IOException error) { System.out.println("Load failed: " + error.getMessage()); }
        return added;
    }

    static class PatientTable {
        private final Integer[] ids;
        private final String[] names;
        private final boolean[] deleted;
        PatientTable(int size) {
            if (size <= 0) throw new IllegalArgumentException("capacity");
            ids = new Integer[size];
            names = new String[size];
            deleted = new boolean[size];
        }

        // Return a match, otherwise the first reusable slot, or -1 if full.
        private int slot(int id) {
            int index = Math.floorMod(id, ids.length);
            int gap = -1;
            for (int count = 0; count < ids.length; count++) {
                if (ids[index] != null) {
                    if (ids[index] == id) return index;
                } else {
                    if (gap == -1) gap = index;
                    if (!deleted[index]) break;  // never used: no match beyond it
                }
                index = (index + 1) % ids.length;
            }
            return gap;
        }

        boolean insert(int id, String name) {
            if (name == null || name.isBlank()) return false;
            int index = slot(id);
            if (index == -1) return false;
            ids[index] = id;
            names[index] = name;
            deleted[index] = false;
            return true;
        }
        String find(int id) {
            int index = slot(id);
            return index == -1 ? null : names[index];
        }
        boolean remove(int id) {
            int index = slot(id);
            if (index == -1 || ids[index] == null) return false;
            ids[index] = null;
            names[index] = null;
            deleted[index] = true;
            return true;
        }
    }

    static void check(String input, Object expected, Object actual) {
        boolean pass = java.util.Objects.equals(expected, actual);
        System.out.printf("%s | expected %s | actual %s | %s%n",
                input, expected, actual, pass ? "PASS" : "FAIL");
        if (!pass) throw new AssertionError(input);
    }

    public static void main(String[] args) throws IOException {
        CircularQueue<String> queue = new CircularQueue<>(2);
        queue.enqueue("A");
        queue.enqueue("B");
        check("A3.1 capacity 2, A B then C", false, queue.enqueue("C"));
        if (!"A".equals(queue.dequeue()) || !queue.enqueue("C")
                || !"B".equals(queue.dequeue()) || !"C".equals(queue.dequeue())) throw new AssertionError();
        check("A3.2 dequeue after draining", null, queue.dequeue());
        PatientTable table = new PatientTable(3);
        if (!table.insert(5, "Jo") || !table.insert(8, "Lee") || !table.insert(11, "Kim"))
            throw new AssertionError("collision");
        if (!table.insert(8, "Li") || table.insert(14, "Al")
                || table.insert(8, null) || table.insert(5, " "))
            throw new AssertionError("unexpected insert result");
        String updated = table.find(5) + "/" + table.find(8) + "/" + table.find(11);
        boolean removed = table.remove(8);
        String after = table.find(8) + "/" + table.find(11);
        boolean repeated = table.remove(8);
        boolean restored = table.insert(8, "Li");
        check("A3.3 size 3: 5 Jo, 8 Lee, 11 Kim, 8 Li, remove 8, find 8/11, remove 8, reinsert 8 Li",
                List.of("Jo/Li/Kim", true, "null/Kim", false, true, "Li"),
                List.of(updated, removed, after, repeated, restored, table.find(8)));
        String miss = table.find(14);
        if (!table.remove(5) || table.remove(5) || !"Kim".equals(table.find(11))
                || !table.insert(11, "Kai") || !table.insert(14, "Al"))
            throw new AssertionError("lost collision or duplicated ID");
        check("A3.4 find 14, remove 5, 11 Kai, 14 Al (miss then 5/8/11/14)",
                "null/null/Li/Kai/Al", miss + "/" + table.find(5) + "/"
                + table.find(8) + "/" + table.find(11) + "/" + table.find(14));
        Path file = Files.createTempFile("patients", ".csv");
        try {
            Files.writeString(file, "bad\n3,Bad,\nX,Jo\n5,Jo\n8,Lee\n11,Kim\n");
            if (loadPatients(file, queue) != 2 || !"5,Jo".equals(queue.dequeue())
                    || !"8,Lee".equals(queue.dequeue())) throw new AssertionError();
        } finally {
            Files.deleteIfExists(file);
        }
    }
}
```

## Final Check

- [ ] Every task was implemented and run in Java console mode.
- [ ] Pseudocode planning was translated into complete Java with explicit types.
- [ ] Required algorithms were not replaced by library shortcuts.
- [ ] My saved evidence contains code and four labelled tests per question, with input, expected result, actual result and verdict.
- [ ] Empty, full, invalid and exception paths were executed.
- [ ] Question totals are 24 + 27 + 24 = 75 marks.
