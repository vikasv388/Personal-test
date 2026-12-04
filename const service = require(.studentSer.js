const service = require("./studentService");
const validateStudent = require("./validation");
const { calculateGrade } = require("./gradeCalculator");

exports.getStudents = (req, res) => {
    const students = service.getAllStudents();

    const result = students.map(student => ({
        ...student,
        grade: calculateGrade(student.marks)
    }));

    res.json(result);
};

exports.addStudent = (req, res) => {
    const error = validateStudent(req.body);

    if (error) {
        return res.status(400).json({ error });
    }

    const student = service.addStudent(req.body);

    res.status(201).json(student);
};

exports.deleteStudent = (req, res) => {
    const deleted = service.deleteStudent(req.params.id);

    if (!deleted) {
        return res.status(404).json({
            error: "Student not found"
        });
    }

    res.json({ message: "Student deleted successfully" });
};

exports.updateStudent = (req, res) => {
    const student = service.updateStudent(
        req.params.id,
        req.body
    );

    if (!student) {
        return res.status(404).json({
            error: "Student not found"
        });
    }

    res.json(student);
};