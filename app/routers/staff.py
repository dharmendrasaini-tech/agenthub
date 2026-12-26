from app.repositories import staff as staff_repo
from fastapi import APIRouter, HTTPException, Depends
from app.schemas.staff import StaffCreate, StaffResponse, StaffUpdate
import psycopg.errors
from app.dependencies import require_admin


router = APIRouter(prefix="/staff", tags=["Staff"])


@router.get("", response_model=list[StaffResponse])
def list_staff():

    return staff_repo.get_all_staff()


@router.get("/{employee_id}", response_model=StaffResponse)
def get_staff(employee_id: str):

    staff = staff_repo.get_staff_by_employee_id(employee_id)

    if staff is None:
        raise HTTPException(status_code=404, detail="Staff not found")

    return staff


@router.post("", status_code=201, response_model=StaffResponse, dependencies=[Depends(require_admin)])
def create_staff(staff_data: StaffCreate):

    staff_data_dict = staff_data.model_dump()

    try:
        created_staff = staff_repo.insert_staff(staff_data_dict)

    except psycopg.errors.UniqueViolation:
        raise HTTPException(status_code=409, detail="Employee id already exists.")

    return created_staff


@router.patch("/{employee_id}", response_model=StaffResponse, dependencies=[Depends(require_admin)])
def update_staff(employee_id: str, staff_data: StaffUpdate):

    staff_data_dict = staff_data.model_dump(exclude_unset=True)

    if not staff_data_dict:
        raise HTTPException(status_code=400, detail="No fields to update.")

    updated_staff = staff_repo.update_staff(employee_id, staff_data_dict)

    if updated_staff is None:
        raise HTTPException(status_code=404, detail="Staff not found")

    return updated_staff



