from sqlalchemy.orm import Session
from fastapi import HTTPException, status, Response, Depends
from ..models import models, schemas

def create(db: Session, sandwiches):
    #Create new instance of Sandwiches model with provided data
    db_sandwiches =models.Sandwich(
        sandwich_name = sandwiches.sandwich_name,
        price = sandwiches.price,
    )
    #add newly created Sandwich object to the database session
    db.add(db_sandwiches)
    #commit changes to the database
    db.commit()
    #refresh sandwiches object to ensure it reflects current state in database
    db.refresh(db_sandwiches)
    #return newly created sandwiches object
    return db_sandwiches

def read_all(db: Session):
    return db.query(models.Sandwich).all()

def read_one(db:Session, sandwiches_id):
    return db.query(models.Sandwich).filter(models.Sandwich.id == sandwiches_id).first()

def update(db: Session, sandwiches_id, sandwiches):
    # Query the database for the specific order to update
    db_sandwiches = db.query(models.Sandwich).filter(models.Sandwich.id == sandwiches_id)
    # Extract the update data from the provided 'order' object
    update_data = sandwiches.model_dump(exclude_unset=True)
    # Update the database record with the new data, without synchronizing the session
    db_sandwiches.update(update_data, synchronize_session=False)
    # Commit the changes to the database
    db.commit()
    # Return the updated order record
    return db_sandwiches.first()


def delete(db: Session, sandwiches_id):
    # Query the database for the specific order to delete
    db_sandwiches = db.query(models.Sandwich).filter(models.Sandwich.id == sandwiches_id)
    # Delete the database record without synchronizing the session
    db_sandwiches.delete(synchronize_session=False)
    # Commit the changes to the database
    db.commit()
    # Return a response with a status code indicating success (204 No Content)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
