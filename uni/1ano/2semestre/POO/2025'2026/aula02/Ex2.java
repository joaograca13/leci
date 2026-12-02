import java.util.Scanner;

public class Ex2 {
    
    public static void main(String[] args) {

        Scanner scanner = new Scanner(System.in);

        System.out.print("Temperatura em Celsius: ");
        double C = scanner.nextInt();

        double F = 1.8*C + 32;

        System.out.printf("%.2f graus celsius equivalem a %.2f graus fahrenheit", C, F);

        scanner.close();
    }
}
