import java.sql.*;
import com.sun.net.httpserver.HttpServer;
import java.io.*;
import java.net.InetSocketAddress;

public class StudentManagement {

    public static void main(String[] args) throws Exception {

        // Variables
        int id = 101;
        String name = "Rahul";
        String course = "BCA";
        int age = 20;

        // Database Connection
        Connection con = DriverManager.getConnection(
            "jdbc:mysql://localhost:3306/college",
            "root",
            "password"
        );

        // Insert Data into Database
        String query = "INSERT INTO students VALUES (?, ?, ?, ?)";

        PreparedStatement ps = con.prepareStatement(query);

        ps.setInt(1, id);
        ps.setString(2, name);
        ps.setString(3, course);
        ps.setInt(4, age);

        ps.executeUpdate();

        System.out.println("Student Added Successfully!");

        // Create API
        HttpServer server = HttpServer.create(
            new InetSocketAddress(8080), 0
        );

        server.createContext("/student", exchange -> {

            String response = "Student ID: " + id +
                    "\nName: " + name +
                    "\nCourse: " + course +
                    "\nAge: " + age;

            exchange.sendResponseHeaders(200, response.getBytes().length);

            OutputStream os = exchange.getResponseBody();
            os.write(response.getBytes());
            os.close();
        });

        server.start();

        System.out.println("API Started Successfully!");
        System.out.println("URL: http://localhost:8080/student");

        con.close();
    }
}
