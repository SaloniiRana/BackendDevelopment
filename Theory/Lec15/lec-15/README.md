# Lecture 15: Data Modeling — Designing Models for Applications

## Lab Exercises Covered
1. **Conceptual E-Commerce Data Model:**
   - `Customer (1) --Places--> (M) Order`
   - `Customer (1) --Has--> (1) Cart`
   - `Cart (M) --Contains--> (N) Product`
   - `Order (M) --Includes--> (N) Product` (via `OrderItem` with `quantity` and `unit_price`)
2. **SQLAlchemy ORM Models (`sqlalchemy_app/models_crud.py`):** Implements `Department`, `Student`, `Course`, and `Enrollment` with bidirectional `back_populates` relationships, cascade deletion, and full CRUD operations.
3. **Mongoose ODM Schemas (`mongoose_app/blog_models.js`):** Implements `Post` and `Comment` schemas with `required`, `unique`, `minlength`/`maxlength`, and `enum` validation rules.
