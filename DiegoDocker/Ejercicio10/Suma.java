import java.util.Scanner;

public class Suma {
    public static void main(String[] args) {
        // Objeto Scanner para leer la entrada del usuario
        Scanner scanner = new Scanner(System.in);
        
        System.out.println("--- Calculadora de Suma ---");

        // 1. Pedir el primer número
        System.out.print("Introduce el primer número: ");
        // Usamos nextLine() y parseamos para manejar la entrada en el contenedor
        String input1 = scanner.nextLine();
        
        // 2. Pedir el segundo número
        System.out.print("Introduce el segundo número: ");
        String input2 = scanner.nextLine();
        
        try {
            int num1 = Integer.parseInt(input1);
            int num2 = Integer.parseInt(input2);
            
            // 3. Calcular la suma
            int resultado = num1 + num2;
            
            // 4. Mostrar el resultado
            System.out.println("La suma de " + num1 + " y " + num2 + " es: " + resultado);
            
        } catch (NumberFormatException e) {
            System.out.println("Error: Asegúrate de introducir números enteros válidos.");
        } finally {
            scanner.close();
        }
    }
}