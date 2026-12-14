import java.io.BufferedWriter;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.time.LocalDateTime;
import java.time.ZoneOffset;
import java.time.format.DateTimeFormatter;
import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;
import java.util.Locale;
import java.util.Random;

/**
 * Crunchy Code · Java Backend Developer · Task 1 dataset generator.
 *
 * Writes the transaction CSV your six queries run against. The file is
 * different for every variant digit, so your answers are yours.
 *
 * Run it from this folder with Java 21 (no compile step needed):
 *
 *     java GenerateTransactions.java 3                 -> transactions-3.csv, 200,000 rows
 *     java GenerateTransactions.java 3 20000           -> transactions-3-20k.csv, 20,000 rows
 *
 * The first argument is YOUR variant digit (last digit of your enrolment
 * reference). The same digit and row count always produce the same file.
 *
 * You may read this file, but do not copy its logic into your solution:
 * your task is to answer questions about the data, not to regenerate it.
 */
public class GenerateTransactions {

    record Txn(String id, long epoch, String customer, String city, String category,
               String method, double amount, String status) {}

    static final String[][] CATEGORIES = {
        {"Breakfast", "Lunch thali", "Dinner", "Snacks", "Beverages", "Monthly meal plan"},
        {"Membership", "Late fee", "Photocopy", "Book sale", "Reading room pass"},
        {"Monthly plan", "Quarterly plan", "Annual plan", "Personal training", "Supplements"},
        {"Blood test", "Imaging", "Consultation", "Home collection", "Health package"},
        {"Monthly fee", "Admission fee", "Exam fee", "Study material", "Crash course"},
        {"Hourly rental", "Daily rental", "Weekly rental", "Damage charge", "Helmet rental"},
        {"B&W printing", "Colour printing", "Binding", "Lamination", "Bulk order"},
        {"Veg lunch plan", "Non-veg lunch plan", "Dinner plan", "One-off meal", "Festival special"},
        {"Hot desk day pass", "Dedicated desk monthly", "Cabin monthly", "Meeting room hours", "Event space"},
        {"Phone repair", "Laptop repair", "Appliance repair", "Spare parts", "Pickup and drop"},
    };

    /** {min, max} rupees per category, same order as CATEGORIES. */
    static final int[][][] PRICES = {
        {{30, 90}, {60, 160}, {70, 220}, {20, 80}, {15, 60}, {1800, 3600}},
        {{300, 1500}, {10, 200}, {2, 60}, {150, 900}, {50, 400}},
        {{800, 2500}, {2200, 6500}, {7000, 22000}, {500, 2000}, {600, 4500}},
        {{250, 2500}, {600, 6000}, {300, 1200}, {100, 300}, {1500, 7500}},
        {{1200, 4500}, {500, 2000}, {200, 800}, {150, 1200}, {2500, 9000}},
        {{60, 250}, {350, 1200}, {1800, 5000}, {200, 6000}, {20, 80}},
        {{2, 400}, {10, 1500}, {40, 250}, {20, 200}, {800, 9000}},
        {{1800, 3200}, {2400, 4200}, {1600, 3000}, {80, 250}, {250, 900}},
        {{250, 600}, {4500, 9000}, {12000, 30000}, {300, 2500}, {3000, 20000}},
        {{300, 6000}, {800, 15000}, {400, 8000}, {50, 4000}, {80, 300}},
    };

    static final String[] CITIES = {"Kolkata", "Howrah", "Salt Lake", "New Town", "Durgapur", "Siliguri", "Asansol", "Kharagpur"};
    static final int[] CITY_WEIGHT = {34, 14, 12, 11, 8, 8, 7, 6};
    static final String[] METHODS = {"UPI", "CARD", "CASH", "WALLET"};
    static final int[] METHOD_WEIGHT = {58, 18, 17, 7};

    public static void main(String[] args) throws IOException {
        if (args.length < 1 || !args[0].matches("[0-9]")) {
            System.err.println("Usage: java GenerateTransactions.java <variant digit 0-9> [rows, default 200000]");
            System.exit(1);
        }
        int variant = Integer.parseInt(args[0]);
        int rows = args.length > 1 ? Integer.parseInt(args[1]) : 200_000;
        Random rnd = new Random(20260L * 31 + variant * 7919L + rows);

        int customers = Math.max(200, rows / 40);
        double[] weight = new double[customers];
        double total = 0;
        for (int i = 0; i < customers; i++) {
            weight[i] = Math.pow(1.0 - rnd.nextDouble(), -0.45); // a few heavy customers, a long tail
            total += weight[i];
        }
        double[] cum = new double[customers];
        double run = 0;
        for (int i = 0; i < customers; i++) { run += weight[i] / total; cum[i] = run; }

        double[] cityRefund = new double[CITIES.length];
        for (int c = 0; c < CITIES.length; c++) cityRefund[c] = 0.025 + rnd.nextDouble() * 0.06;

        String[] cats = CATEGORIES[variant];
        int[][] prices = PRICES[variant];
        long start = LocalDateTime.of(2025, 1, 1, 0, 0).toEpochSecond(ZoneOffset.UTC);
        long end = LocalDateTime.of(2026, 1, 1, 0, 0).toEpochSecond(ZoneOffset.UTC);

        int base = (int) Math.round(rows * 0.996);
        List<Txn> list = new ArrayList<>(rows + 16);
        for (int i = 0; i < base; i++) {
            int cust = pick(cum, rnd.nextDouble());
            int city = pickWeighted(CITY_WEIGHT, rnd);
            int cat = rnd.nextInt(cats.length);
            double r = rnd.nextDouble();
            double amount = prices[cat][0] + (prices[cat][1] - prices[cat][0]) * r * r;
            if (rnd.nextDouble() < 0.0012) amount *= 15 + rnd.nextInt(30); // rare outliers
            long epoch = start + (long) (Math.pow(rnd.nextDouble(), 0.92) * (end - start));
            double s = rnd.nextDouble();
            String status = s < 0.03 ? "FAILED" : (s < 0.03 + cityRefund[city] ? "REFUNDED" : "SUCCESS");
            list.add(new Txn(null, epoch, String.format("C%05d", cust + 1), CITIES[city], cats[cat],
                    METHODS[pickWeighted(METHOD_WEIGHT, rnd)], Math.round(amount * 100) / 100.0, status));
        }
        // The same payment recorded twice by a retrying terminal: new id, everything else identical.
        while (list.size() < rows) {
            Txn t = list.get(rnd.nextInt(base));
            list.add(new Txn(null, t.epoch(), t.customer(), t.city(), t.category(), t.method(), t.amount(), t.status()));
        }
        list.sort(Comparator.comparingLong(Txn::epoch));

        String suffix = rows == 200_000 ? "" : "-" + (rows % 1000 == 0 ? (rows / 1000) + "k" : String.valueOf(rows));
        Path out = Path.of("transactions-" + variant + suffix + ".csv");
        DateTimeFormatter fmt = DateTimeFormatter.ofPattern("yyyy-MM-dd'T'HH:mm:ss");
        int idBase = 100000 + variant * 1_000_000;
        try (BufferedWriter w = Files.newBufferedWriter(out, StandardCharsets.UTF_8)) {
            w.write("txn_id,timestamp,customer_id,city,category,payment_method,amount,status\n");
            int n = 0;
            for (Txn t : list) {
                String id = "T" + (idBase + n++ * 3 + rnd.nextInt(3));
                w.write(id + "," + LocalDateTime.ofEpochSecond(t.epoch(), 0, ZoneOffset.UTC).format(fmt) + ","
                        + t.customer() + "," + t.city() + "," + t.category() + "," + t.method() + ","
                        + String.format(Locale.ROOT, "%.2f", t.amount()) + "," + t.status() + "\n");
            }
        }
        System.out.println("Wrote " + list.size() + " rows to " + out.toAbsolutePath());
    }

    static int pick(double[] cum, double u) {
        int lo = 0, hi = cum.length - 1;
        while (lo < hi) { int mid = (lo + hi) >>> 1; if (cum[mid] < u) lo = mid + 1; else hi = mid; }
        return lo;
    }

    static int pickWeighted(int[] w, Random rnd) {
        int sum = 0; for (int x : w) sum += x;
        int r = rnd.nextInt(sum);
        for (int i = 0; i < w.length; i++) { r -= w[i]; if (r < 0) return i; }
        return w.length - 1;
    }
}
