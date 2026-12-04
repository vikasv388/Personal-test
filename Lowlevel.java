
public class GradeCalculator {

    public static void main(String[] args) {

        int marks = 85;
        String grade;

        if (marks >= 90) {
            grade = "A+";
        }
        else if (marks >= 80) {
            grade = "A";
        }
        else if (marks >= 70) {
            grade = "B";
        }
        else if (marks >= 60) {
            grade = "C";
        }
        else if (marks >= 40) {
            grade = "D";
        }
        else {
            grade = "Fail";
        }

        System.out.println("Student Marks: " + marks);
        System.out.println("Student Grade: " + grade);

        System.out.println("Grade Length: " + grade.length());

        if (marks > 100) {
            System.out.println("Invalid Marks");
        }
    }
}
