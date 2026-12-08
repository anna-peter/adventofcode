import java.io.File;
import java.io.FileNotFoundException;
import java.util.Scanner;

public class template {
    // true = run on the small example (test.txt), false = run on the real puzzle input (input.txt)
    static final boolean TEST = true;
    static final String DAY = "template";

    public static void main(String[] args) {
        // paths are relative to the 2026 folder (the VS Code workspace)
        File in = new File(DAY + "/" + (TEST ? "test.txt" : "input.txt"));

        try (Scanner scan = new Scanner(in)) {
            // initialize variables
            long result = 0;

            // go through every line
            while (scan.hasNextLine()) {
                String line = scan.nextLine();
                System.out.println(line);

                // go through every character
                for (int i = 0; i < line.length(); i++) {

                }
            }

            System.out.println("result: " + result);
        } catch (FileNotFoundException e) {
            e.printStackTrace();
        }
    }
}
