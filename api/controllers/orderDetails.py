from sqlalchemy.orm import Session
from fastapi import HTTPException, status, Response, Depends
from ..models import models, schemas


def create(db: Session, orderDetails):
    # Create a new instance of the Order_details model with the provided data
    db_orderDetails = models.OrderDetail(
        order_id = orderDetails.order_id,
        sandwich_id=orderDetails.sandwich_id,
        amount=orderDetails.amount
    )
    # Add the newly created Order_details object to the database session
    db.add(db_orderDetails)
    # Commit the changes to the database
    db.commit()
    # Refresh the Order_details object to ensure it reflects the current state in the database
    db.refresh(db_orderDetails)
    # Return the newly created Order_details object
    return db_orderDetails


def read_all(db: Session):
    return db.query(models.OrderDetail).all()


def read_one(db: Session, OrderDetail_id):
    return db.query(models.OrderDetail).filter(models.OrderDetail.id == OrderDetail_id).first()


def update(db: Session, orderDetail_id, orderDetail):
    # Query the database for the specific Order_details to update
    db_orderDetails = db.query(models.OrderDetail).filter(models.OrderDetail.id == orderDetail_id)
    # Extract the update data from the provided 'Order_details' object
    update_data = orderDetail.model_dump(exclude_unset=True)
    # Update the database record with the new data, without synchronizing the session
    db_orderDetails.update(update_data, synchronize_session=False)
    # Commit the changes to the database
    db.commit()
    # Return the updated Order_details record
    return db_orderDetails.first()


def delete(db: Session, orderDetail_id):
    # Query the database for the specific order to delete
    db_orderDetails = db.query(models.OrderDetail).filter(models.OrderDetail.id == orderDetail_id)
    # Delete the database record without synchronizing the session
    db_orderDetails.delete(synchronize_session=False)
    # Commit the changes to the database
    db.commit()
    # Return a response with a status code indicating success (204 No Content)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
