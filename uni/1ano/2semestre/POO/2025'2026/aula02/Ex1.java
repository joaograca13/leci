import java.util.Scanner;

public class Ex1 {
        
    public static void main(String[] args) {

        Scanner scanner = new Scanner(System.in);

        System.out.print("Distância em kilometros: ");

        double quilometros = scanner.nextInt();

        double milhas = quilometros / 1.609;

        System.out.printf( "%.2f quilometros equivalem a %.2f milhas.%n", quilometros, milhas);

        scanner.close();
    }   

}
