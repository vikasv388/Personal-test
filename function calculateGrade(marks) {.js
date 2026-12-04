function calculateGrade(marks) {
    if (marks >= 90) return "A+";
    if (marks >= 80) return "A";
    if (marks >= 70) return "B";
    if (marks >= 60) return "C";
    if (marks >= 40) return "D";

    return "Fail";
}

function calculatePercentage(marks) {
    return (marks / 100) * 100;
}

module.exports = {
    calculateGrade,
    calculatePercentage
};