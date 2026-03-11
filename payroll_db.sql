-- MySQL Database Dump for Payroll System
-- Created for CS Project

CREATE DATABASE IF NOT EXISTS payroll_system;
USE payroll_system;

-- Table structure for table `employees`
DROP TABLE IF EXISTS `employees`;
CREATE TABLE `employees` (
  `emp_id` int NOT NULL,
  `name` varchar(100) DEFAULT NULL,
  `department` varchar(100) DEFAULT NULL,
  `basic_salary` decimal(10,2) DEFAULT NULL,
  PRIMARY KEY (`emp_id`)
);

-- Example data to show the teacher it works
INSERT INTO `employees` VALUES 
(101,'Rahul','IT',55000.00),
(102,'Priya','HR',48000.00),
(103,'Amit','Finance',60000.00);