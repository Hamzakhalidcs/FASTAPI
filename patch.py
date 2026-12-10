""""
PATCH (Partial Update), updates only the selecting filed without sending 
the entire object, for example change only salary in a single record. 
"""


from fastapi import FastAPI, HTTPException
from classes import *
# Import get_connection from the file where you defined it

app = FastAPI()

@app.patch("/employees_patch/{employee_id}", response_model=EmployeeResponse)
def patch_employee(employee_id: int, employee: EmployeePatch):

    updated_data = employee.model_dump(exclude_unset=True)

    if not updated_data:
        raise HTTPException(
            status_code=400,
            detail="No fields provided to update!"
        )

    columns = list(updated_data.keys())

    set_clause = ", ".join(
        f"{column} = %s" for column in columns
    )

    values = list(updated_data.values())
    values.append(employee_id)

    with get_connection() as conn:
        with conn.cursor() as cur:

            query = f"""
                UPDATE employees
                SET {set_clause}
                WHERE id = %s
                RETURNING id, name, department, salary
            """

            cur.execute(query, values)

            updated_employee = cur.fetchone()

            if updated_employee is None:
                raise HTTPException(
                    status_code=404,
                    detail=f"Employee with ID {employee_id} not found!"
                )

        conn.commit()

    return {
        "id": updated_employee[0],
        "name": updated_employee[1],
        "department": updated_employee[2],
        "salary": updated_employee[3]
    }

"""
Phase 1: Advanced FastAPI + PostgreSQL
1. PATCH  Partial Updates
   Completed
   
   Updating selected fields without replacing the entire record.
2. SQL JOINs and Relationships
   
   Learn INNER JOIN, LEFT JOIN, RIGHT JOIN, and connecting multiple tables.
3. Database Connection Management
   
   Connection handling, transactions, commit, rollback, and error handling.
4. Authentication and Authorization
   
   Password hashing, JWT tokens, login, and protected endpoints.
5. FastAPI Project Structure
   
   Organizing routes, models, database connections, and configuration into separate files.
6. Testing and Deployment
   
   API testing, automated tests, environment variables, and deploying an application.

"""
