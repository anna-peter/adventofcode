import java.io.File;
import java.io.FileNotFoundException;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Scanner;

public class dec1 {
    // true = run on the small example (test.txt), false = run on the real puzzle input (input.txt)
    static final boolean TEST = false;

    public static void main(String[] args) {
        // run this from inside the dec1 folder: java dec1.java
        File in = new File(TEST ? "test.txt" : "input.txt");

        try (Scanner scan = new Scanner(in)) {
            long result = 0;
            HashMap<Integer, Integer> map = new HashMap<>(); // store how often each number appears

            // go through every line
            while (scan.hasNextLine()) {
                String line = scan.nextLine().trim();
                if (line.isEmpty()) continue;
                int id = Integer.parseInt(line);
                map.put(id, map.getOrDefault(id, 0) + 1);
            }

            // sort IDs by how often they appear, most frequent first
            List<Integer> ids = new ArrayList<>(map.keySet());
            ids.sort((a, b) -> map.get(b) - map.get(a));

            // multiply the 3 most frequent IDs
            result = (long) ids.get(0) * ids.get(1) * ids.get(2);
            System.out.println("result: " + result);
        } catch (FileNotFoundException e) {
            e.printStackTrace();
        }
    }
}
