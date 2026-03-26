from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware

from .models import models, schemas
from .controllers import orders, sandwiches, resources, recipes, orderDetails
from .dependencies.database import engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/orders/", response_model=schemas.Order, tags=["Orders"])
def create_order(order: schemas.OrderCreate, db: Session = Depends(get_db)):
    return orders.create(db=db, order=order)


@app.get("/orders/", response_model=list[schemas.Order], tags=["Orders"])
def read_orders(db: Session = Depends(get_db)):
    return orders.read_all(db)


@app.get("/orders/{order_id}", response_model=schemas.Order, tags=["Orders"])
def read_one_order(order_id: int, db: Session = Depends(get_db)):
    order = orders.read_one(db, order_id=order_id)
    if order is None:
        raise HTTPException(status_code=404, detail="User not found")
    return order


@app.put("/orders/{order_id}", response_model=schemas.Order, tags=["Orders"])
def update_one_order(order_id: int, order: schemas.OrderUpdate, db: Session = Depends(get_db)):
    order_db = orders.read_one(db, order_id=order_id)
    if order_db is None:
        raise HTTPException(status_code=404, detail="User not found")
    return orders.update(db=db, order=order, order_id=order_id)


@app.delete("/orders/{order_id}", tags=["Orders"])
def delete_one_order(order_id: int, db: Session = Depends(get_db)):
    order = orders.read_one(db, order_id=order_id)
    if order is None:
        raise HTTPException(status_code=404, detail="User not found")
    return orders.delete(db=db, order_id=order_id)



#sandwiches API endpoints
@app.post("/sandwiches/", response_model=schemas.Sandwich, tags=["Sandwiches"])
def create_sandwich(sandwich: schemas.SandwichCreate, db:Session = Depends(get_db)):
    return sandwiches.create(db=db, sandwiches=sandwich)

@app.get("/sandwiches/", response_model=list[schemas.Sandwich], tags=["Sandwiches"])
def read_sandwiches(db: Session = Depends(get_db)):
    return sandwiches.read_all(db)

@app.get("/sandwiches/{sandwiches_id}", response_model=schemas.Sandwich, tags=["Sandwiches"])
def read_one_sandwich(sandwiches_id: int, db: Session = Depends(get_db)):
    sandwich = sandwiches.read_one(db, sandwiches_id=sandwiches_id)
    if sandwich is None:
        raise HTTPException(status_code=404, detail="User not found")
    return sandwich

@app.put("/sandwiches/{sandwiches_id}", response_model=schemas.Sandwich, tags=["Sandwiches"])
def update_one_sandwich(sandwiches_id: int, sandwich: schemas.SandwichUpdate, db:Session = Depends(get_db)):
    sandwiches_db = sandwiches.read_one(db, sandwiches_id=sandwiches_id)
    if sandwiches_db is None:
        raise HTTPException(status_code=404, detail="User not found")
    return sandwiches.update(db=db, sandwiches=sandwich, sandwiches_id=sandwiches_id)

@app.delete("/sandwiches/{sandwiches_id}", tags=["Sandwiches"])
def delete_one_sandwich(sandwiches_id: int, db: Session = Depends(get_db)):
    sandwich = sandwiches.read_one(db, sandwiches_id=sandwiches_id)
    if sandwich is None:
        raise HTTPException(status_code=404, detail="User not found")
    return sandwiches.delete(db=db, sandwiches_id=sandwiches_id)


#Resources API endpoints
@app.post("/resources/", response_model=schemas.Resource, tags=["Resources"])
def create_resource(resource: schemas.ResourceCreate, db: Session = Depends(get_db)):
    return resources.create(db=db, resources=resource)


@app.get("/resources/", response_model=list[schemas.Resource], tags=["Resources"])
def read_resource(db: Session = Depends(get_db)):
    return resources.read_all(db)


@app.get("/resources/{resources}", response_model=schemas.Resource, tags=["Resources"])
def read_one_resource(resources_id: int, db: Session = Depends(get_db)):
    resource = resources.read_one(db, resources_id=resources_id)
    if resource is None:
        raise HTTPException(status_code=404, detail="User not found")
    return resource


@app.put("/resources/{resources_id}", response_model=schemas.Resource, tags=["Resources"])
def update_one_resource(resources_id: int, resource: schemas.ResourceUpdate, db: Session = Depends(get_db)):
    resources_db = resources.read_one(db, resources_id=resources_id)
    if resources_db is None:
        raise HTTPException(status_code=404, detail="User not found")
    return resources.update(db=db, resources=resource, resources_id=resources_id)


@app.delete("/resources/{resources_id}", tags=["Resources"])
def delete_one_resource(resources_id: int, db: Session = Depends(get_db)):
    resource = resources.read_one(db, resources_id=resources_id)
    if resource is None:
        raise HTTPException(status_code=404, detail="User not found")
    return resources.delete(db=db, resources_id=resources_id)



#order_details API endpoints
@app.post("/orderDetails/", response_model=schemas.OrderDetail, tags=["orderDetails"])
def OrderDetailCreate(orderDetail: schemas.OrderDetailCreate, db: Session = Depends(get_db)):
    return orderDetails.create(db=db, orderDetails=orderDetail)


@app.get("/orderDetails/", response_model=list[schemas.OrderDetail], tags=["orderDetails"])
def read_orderDetails(db: Session = Depends(get_db)):
    return orderDetails.read_all(db)


@app.get("/orderDetails/{orderDetails_id}", response_model=schemas.OrderDetail, tags=["orderDetails"])
def read_one_order_details(orderDetails_id: int, db: Session = Depends(get_db)):
    orderDetail = orderDetails.read_one(db, OrderDetail_id=orderDetails_id)
    if orderDetail is None:
        raise HTTPException(status_code=404, detail="User not found")
    return orderDetail


@app.put("/orderDetails/{orderDetails_id}", response_model=schemas.OrderDetail, tags=["orderDetails"])
def update_one_order_detail(orderDetails_id: int, orderDetail: schemas.OrderDetailUpdate, db: Session = Depends(get_db)):
    orderDetailDb= orderDetails.read_one(db, OrderDetail_id=orderDetails_id)
    if orderDetailDb is None:
        raise HTTPException(status_code=404, detail="User not found")
    return orderDetails.update(db=db, orderDetail_id=orderDetails_id, orderDetail=orderDetail)


@app.delete("/orderDetails/{orderDetails_id}", tags=["Order_details"])
def delete_one_order_detail(orderDetails_id: int, db: Session = Depends(get_db)):
    orderDetailsDb = orderDetails.read_one(db, OrderDetail_id=orderDetails_id)
    if orderDetailsDb is None:
        raise HTTPException(status_code=404, detail="User not found")
    return orderDetailsDb.delete(db=db, orderDetail_id=orderDetails_id)



#Recipes API endpoints
@app.post("/recipes/", response_model=schemas.Recipe, tags=["Recipes"])
def create_recipes(recipe: schemas.RecipeCreate, db: Session = Depends(get_db)):
    return recipes.create(db=db, recipes=recipe)


@app.get("/recipes/", response_model=list[schemas.Recipe], tags=["Recipes"])
def read_recipes(db: Session = Depends(get_db)):
    return recipes.read_all(db)


@app.get("/recipes/{recipes}", response_model=schemas.Recipe, tags=["Recipes"])
def read_one_recipes(recipes_id: int, db: Session = Depends(get_db)):
    recipe = recipes.read_one(db, recipes_id=recipes_id)
    if recipe is None:
        raise HTTPException(status_code=404, detail="User not found")
    return recipe


@app.put("/recipes/{recipes_id}", response_model=schemas.Recipe, tags=["Recipes"])
def update_one_recipes(recipes_id: int, recipe: schemas.RecipeUpdate, db: Session = Depends(get_db)):
    recipes_db = recipes.read_one(db, recipes_id=recipes_id)
    if recipes_db is None:
        raise HTTPException(status_code=404, detail="User not found")
    return recipes.update(db=db, recipes=recipe, recipes_id=recipes_id)


@app.delete("/recipes/{recipes_id}", tags=["Recipes"])
def delete_one_recipes(recipes_id: int, db: Session = Depends(get_db)):
    recipe = recipes.read_one(db, recipes_id=recipes_id)
    if recipe is None:
        raise HTTPException(status_code=404, detail="User not found")
    return recipes.delete(db=db, recipes_id=recipes_id)



