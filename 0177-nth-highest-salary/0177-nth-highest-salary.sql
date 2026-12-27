CREATE FUNCTION getNthHighestSalary(N INT) RETURNS INT
BEGIN
  RETURN (
     select distinct salary as getNthHighestSalary from 
     (
        select salary,Dense_Rank()over(order by salary desc) as rk
        from Employee
     ) ranked where rk=n

  );
END