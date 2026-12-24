public class Operators {
    public static void main(String] args) {

        int a  10;
        int b  5;

        // 1. Arithmetic Operators
        System.out.println("Arithmetic Operators:");
        System.out.println("Addition: "  (a + b));
        System.out.println("Subtraction: "  (a - b));
        System.out.println("Multiplication: "  (a * b));
        System.out.println("Division: "  (a / b));
        System.out.println("Modulus: "  (a % b));

        // 2. Relational Operators
        System.out.println("\nRelational Operators:")
        System.out.println(a > b)
        System.out.println(a < b)
        System.out.println(a == b)
        System.out.println(a != b)
        System.out.println(a >= b)
        System.out.println(a <= b)

        // 3. Logical Operators
        System.out.println("\nLogical Operators:");
        System.out.println(a > b  b > 0);
        System.out.println(a > b  b < 0);
        System.out.println(!(a > b));

        // 4. Assignment Operators
        System.out.println("\nAssignment Operators:");
        int c = 10;
        c += 5;
        System.out.println("c += 5: " + c);

        c -= 3;
        System.out.println("c -= 3: " + c);

        // 5. Unary Operators
        System.out.println("\nUnary Operators:");
        int x = 5;
        System.out.println("Increment: " + (++x));
        System.out.println("Decrement: " + (--x));

        // 6. Ternary Operator
        System.out.println("\nTernary Operator:");
        int age = 20;
        String result = (age >= 18) ? "Adult" : "Minor";
        System.out.println(result);
    
