import java.util.Scanner;

public class Ex3 {
    public static void main(String[] args) {

        Scanner scanner = new Scanner(System.in);
        System.out.print("Quantidade de agua(ml): ");
        double agua = scanner.nextInt();

        // quantidade de agua em quilogramas porque fodasse
        double M = agua*(1.0/1000.0);

        System.out.printf("Temperatura inicial: ");
        double Ti = scanner.nextInt();

        System.out.printf("Temperatura final: ");
        double Tf = scanner.nextInt();

        double Q = M*(Tf - Ti)*4184;

        System.out.printf("energia é %.02f joules", Q);

        scanner.close();

    }
}
