function validateStudent(student) {
    if (!student.name || !student.rollNo) {
        return "Name and Roll Number are required";
    }

    if (
        student.marks === undefined ||
        student.marks < 0 ||
        student.marks > 100
    ) {
        return "Marks must be between 0 and 100";
    }

    return null;
}

module.exports = validateStudent;