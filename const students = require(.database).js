const students = require("./database");

function getAllStudents() {
    return students;
}

function addStudent(student) {
    const newStudent = {
        id: Date.now(),
        ...student
    };

    students.push(newStudent);

    return newStudent;
}

function deleteStudent(id) {
    const index = students.findIndex(
        student => student.id === Number(id)
    );

    if (index === -1) return false;

    students.splice(index, 1);
    return true;
}

function updateStudent(id, data) {
    const student = students.find(
        student => student.id === Number(id)
    );

    if (!student) return null;

    Object.assign(student, data);

    return student;
}

module.exports = {
    getAllStudents,
    addStudent,
    deleteStudent,
    updateStudent
};