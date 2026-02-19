# Flow Diagrams for Chuks Kitchen Backend

## 1. User Registration & Verification Flow

### Flow Description
1. User submits registration details (email/phone, password, etc.).
2. Backend validates input and checks for duplicate accounts.
3. If valid, an OTP is generated and sent to the user.
4. User submits OTP for verification.
5. Backend verifies OTP and activates the account.

### Diagram
```
[User] --> [POST /signup] --> [Validate Input] --> [Check Duplicates] --> [Generate OTP] --> [Send OTP]
[User] --> [POST /verify] --> [Verify OTP] --> [Activate Account]
```

## 2. Cart & Ordering Flow

### Flow Description
1. User browses meals and adds items to the cart.
2. Backend checks item availability and updates the cart.
3. User places an order.
4. Backend validates the cart and creates an order.
5. Order status is updated as it progresses through the lifecycle.

### Diagram
```
[User] --> [GET /foods] --> [Browse Meals]
[User] --> [POST /cart/add] --> [Check Availability] --> [Update Cart]
[User] --> [POST /orders] --> [Validate Cart] --> [Create Order] --> [Update Order Status]
```

## 3. Admin Food Management Flow

### Flow Description
1. Admin adds or updates food items.
2. Backend validates input and updates the database.
3. Admin manages availability and pricing.

### Diagram
```
[Admin] --> [POST /foods] --> [Validate Input] --> [Update Database]
[Admin] --> [PUT /foods/{id}] --> [Update Availability/Pricing]
```

## 4. Order Status Lifecycle

### Flow Description
1. Order progresses through the following states:
   - Pending → Confirmed → Preparing → Out for Delivery → Completed
   - Orders can also be cancelled by the customer or admin.

### Diagram
```
[Order] --> [Pending] --> [Confirmed] --> [Preparing] --> [Out for Delivery] --> [Completed]
[Order] --> [Cancelled]
```