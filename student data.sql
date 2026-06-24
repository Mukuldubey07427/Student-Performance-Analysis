CREATE DATABASE student_analysis;
USE student_analysis;

CREATE TABLE students(
    Student_ID INT PRIMARY KEY,
    Name VARCHAR(50),
    Gender VARCHAR(10),
    Attendance INT,
    Study_Hours INT,
    Marks INT
);

INSERT INTO students VALUES
(1,'Reeyansh','Male',85,4,78),
(2,'Anjali','Female',92,6,89),
(3,'Ravi','Male',70,2,60),
(4,'Neha','Female',95,7,94),
(5,'Kritagya','Male',80,3,99),
(6,'Pooja','Female',88,5,84),
(7,'Rahul','Male',65,1,50),
(8,'khushi','Female',90,6,91),
(9,'prince','Male',75,3,68),
(10,'Sneha','Female',98,8,97);

SELECT * FROM students;