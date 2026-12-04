const students = require("./database");
const { calculateGrade } = require("./gradeCalculator");

function generateReport() {
    const total = students.length;

    const average = total
        ? students.reduce(
            (sum, student) => sum + student.marks, 0
        ) / total
        : 0;

    const passed = students.filter(
        student => student.marks >= 40
    ).length;

    console.log("STUDENT REPORT");
    console.log("--------------------");
    console.log("Total Students:", total);
    console.log("Average Marks:", average);
    console.log("Passed Students:", passed);
    console.log("Failed Students:", total - passed);

    students.forEach(student => {
        console.log(
            student.name,
            calculateGrade(student.marks)
        );
    });
}

module.exports = generateReport;