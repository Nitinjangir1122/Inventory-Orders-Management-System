from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import Product, Order
from schemas import OrderCreate, OrderResponse

router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)


# CREATE ORDER
@router.post("/", response_model=OrderResponse, status_code=201)
def create_order(
    order_data: OrderCreate,
    db: Session = Depends(get_db)
):

    try:
        # Find the product
        product = db.query(Product).filter(
            Product.id == order_data.product_id
        ).first()

        if product is None:
            raise HTTPException(
                status_code=404,
                detail="Product not found"
            )

        # Check stock availability
        if product.stock < order_data.quantity:
            raise HTTPException(
                status_code=400,
                detail="Insufficient stock available"
            )

        # Calculate total price
        total_price = product.price * order_data.quantity

        # Reduce inventory
        product.stock -= order_data.quantity

        # Create order
        new_order = Order(
            product_id=product.id,
            quantity=order_data.quantity,
            total_price=total_price,
            status="Placed"
        )

        db.add(new_order)

        # Save changes
        db.commit()
        db.refresh(new_order)

        return new_order

    except HTTPException:
        raise

    except Exception:
        db.rollback()

        raise HTTPException(
            status_code=500,
            detail="Failed to process order"
        )


# GET ALL ORDERS
@router.get("/", response_model=list[OrderResponse])
def get_orders(db: Session = Depends(get_db)):
    orders = db.query(Order).all()

    return orders


# GET ORDER BY ID
@router.get("/{order_id}", response_model=OrderResponse)
def get_order(
    order_id: int,
    db: Session = Depends(get_db)
):

    order = db.query(Order).filter(
        Order.id == order_id
    ).first()

    if order is None:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    return order