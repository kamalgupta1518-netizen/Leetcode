# Write your MySQL query statement below
select(select distinct salary from (
    select  salary,Dense_Rank()over(order by salary desc)
    as rk from Employee
)ranked where rk=2)as SecondHighestSalary;