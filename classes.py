from pydantic import BaseModel, Field, field_validator
import psycopg

def get_connection():
    return psycopg.connect(
        dbname= "sql_practice",
        user="macbook_user",
        host="/tmp"
    )


class Product(BaseModel):
    product: str = Field(min_length=1)
    price: int = Field(gt=0)


class ProductResponse(BaseModel):
    id: int
    product: str
    price: int


class ProductsResponse(BaseModel):
    Products: list[ProductResponse]
    total_records: int
    total_pages: int
    current_page: int
    limit: int

class ProductCreateResponse(BaseModel):
    message: str
    Product: ProductResponse

class ProductDeleteResponse(BaseModel):
    message: str
    product: ProductResponse

class ProductsCursorResponse(BaseModel):
    Products: list[ProductResponse]
    next_cursor: int | None
    limit: int

class EmployeeResponse(BaseModel):
    id : int
    name : str
    department : str
    salary : int 

class EmployeesResponse(BaseModel):
    employees : list[EmployeeResponse]
    total_employees : int 

class EmployeeCreate(BaseModel):
    name : str
    department : str
    salary : int

class Employeeupdate(BaseModel):
    name : str
    department : str
    salary : int

class EmployeePatch(BaseModel):
    name : str | None = None
    department : str | None = None
    salary : str | None = None

    @field_validator("name", "department", "salary")
    @classmethod
    def reject_null(cls, value):
        if value is None:
            raise ValueError("Field can not be Null")
        return value