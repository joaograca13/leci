import java.time.LocalDate;
import java.util.Scanner;


public class ex6 {
    public static int daysInMonth(int month, int year) {
        switch (month) {
            case 1: case 3: case 5: case 7:
            case 8: case 10: case 12: return 31;
            case 4: case 6: case 9: case 11: return 30;
            case 2:
                boolean leap = (year % 4 == 0 && year % 100 != 0) || (year % 400 == 0);
                return leap ? 29 : 28;
            default: return -1;
        }
    }

    public static int toSundayBasedIndex(int month, int year) {
        LocalDate date = LocalDate.of(year, month, dayOfMonth: 1);
    }
}
