# ZAFRAN – Technical Documentation

## 1. Project Overview

ZAFRAN is a food delivery platform consisting of two Flutter applications:

1. **ZAFRAN Customer App** – Allows customers to browse food products, manage addresses, place orders, and receive notifications.
2. **ZAFRAN Admin App** – Allows administrators to manage products, customers, orders, notifications, and application settings.

Both applications use Firebase services for authentication, database operations, file storage, and push notifications.

## 2. Technology Stack

| Technology | Purpose |
|---|---|
| Flutter | Mobile application development |
| Dart | Application programming language |
| Firebase Authentication | User authentication |
| Cloud Firestore | Application database |
| Firebase Storage | Image and file storage |
| Firebase Cloud Messaging (FCM) | Push notifications |
| Google Maps | Map display and address selection |
| Geolocator | Device location |
| Geocoding | Address and coordinate conversion |
| Express.js | Backend API |
| Firebase Admin SDK | Server-side Firebase operations |

## 3. Project Structure

The project contains two separate Flutter applications.

### 3.1 Customer Application

Project folder:

`zafran_customer`

The customer application handles:

- Customer registration and login.
- Google Sign-In.
- Home screen and product browsing.
- Product categories and product details.
- Shopping cart and favorites.
- Customer profile.
- Saved delivery addresses.
- Delivery and pickup options.
- Checkout and order placement.
- Payment method selection.
- Order notifications.

### 3.2 Admin Application

Project folder:

`zafran_admin`

The admin application handles:

- Administrator login.
- Dashboard.
- Order management.
- Product management.
- Customer management.
- Notification management.
- Application settings.

## 4. Firebase Configuration

Both applications use the same Firebase project.

**Firebase Project ID:** `fooddeliveryapp-5947a`

Firebase provides the main cloud services used by the applications.

### 4.1 Firebase Authentication

Firebase Authentication manages user authentication.

Supported authentication methods include:

- Email and password.
- Google Sign-In.

The application checks the authenticated user's role to determine which home screen should be displayed.

### 4.2 Role-Based Access

The application checks the user's document in the `users` collection.

The user's role determines access:

- `admin` – Opens the Admin Home Screen.
- Other customer roles – Open the Customer Home Screen.

The exact role values and authorization rules should also be enforced through appropriate Firestore security rules.

## 5. Cloud Firestore Database

The applications use Cloud Firestore to store application data.

The main collections include:

| Collection | Purpose |
|---|---|
| `users` | Customer and administrator information |
| `products` | Food product information |
| `orders` | Customer orders |
| `homeContent` | Home screen content |
| `paymentMethods` | Available payment methods |
| `settings` | Application configuration |
| `addons` | Product add-on information |
| `notifications` | Customer notifications |

### 5.1 Users Collection

The `users` collection stores user information.

Known fields and related data include:

- User ID.
- Role.
- Profile information.
- Profile image URL.
- Saved addresses.
- FCM device token.

The profile image is stored in Firebase Storage under:

`profile_images/{uid}.jpg`

The profile image URL is saved in the user's Firestore document.

### 5.2 Products Collection

The `products` collection stores food product information.

Known product fields include:

- `name`
- `price`
- `category`
- `image`
- `description`
- `addons`

Product add-ons can contain:

- Add-on name.
- Add-on price.

The customer application reads product information from Firestore to display the available menu.

The administrator application provides product management functionality.

### 5.3 Orders Collection

The `orders` collection stores customer order information.

Known order fields include:

| Field | Description |
|---|---|
| `userId` | ID of the customer |
| `items` | Products included in the order |
| `subtotal` | Subtotal before additional charges |
| `deliveryFee` | Delivery charges |
| `tax` | Applicable tax |
| `total` | Final order amount |
| `orderNotes` | Additional customer instructions |
| `addressId` | Selected saved address |
| `paymentId` | Selected payment method reference |
| `orderMode` | Delivery or pickup |
| `deliveryLocation` | Delivery location information |
| `status` | Current order status |
| `notificationSent` | Notification tracking field |
| `createdAt` | Order creation timestamp |

A newly placed order starts with the `pending` status.

### 5.4 Settings Collection

The customer checkout reads application configuration from:

`settings/app`

Known configuration values include:

- `deliveryFee`
- `taxRate`

These values are used to calculate the order total.

The exact configured values should be checked in the live Firestore database.

### 5.5 Payment Methods Collection

The `paymentMethods` collection stores available payment methods.

The checkout screen reads enabled payment methods and displays them to customers.

The currently enabled payment options should be verified from Firestore rather than assumed.

## 6. Customer Application Workflow

### 6.1 Authentication

1. Customer opens the application.
2. Customer signs in using an available authentication method.
3. Firebase Authentication verifies the account.
4. The application loads the user's information.
5. The customer is directed to the Home Screen.

### 6.2 Product Browsing

1. The customer opens the Home Screen.
2. The application retrieves product and home screen information.
3. Products are displayed by category.
4. The customer opens a product to view its details.
5. The customer can select available add-ons.

### 6.3 Shopping Cart

The cart allows customers to:

- Add products.
- Update product quantities.
- Select product add-ons.
- Review cart items.
- View the subtotal.

The application uses cart state management to maintain selected items.

### 6.4 Address Management

The application uses location services and Google Maps to help customers select delivery addresses.

Address functionality includes:

- Current location detection.
- Map-based address selection.
- Address saving.
- Home and Work address types.
- Automatic nearby address selection.

Saved addresses are stored inside the user's document in Firestore.

Address records include:

- Address title.
- Address line.
- Latitude.
- Longitude.
- Delivery availability.

The application uses a 150-meter radius for automatic nearby Home or Work address selection.

### 6.5 Checkout Process

The checkout process supports two order modes:

**Delivery**
- Customer selects a saved delivery address.
- The application checks delivery availability.
- Delivery charges are applied according to application settings.

**Pickup**
- Customer selects pickup.
- Delivery fee is zero.

The application calculates:

`Total = Subtotal + Delivery Fee + Tax`

The delivery fee and tax rate are read from `settings/app`.

The customer then selects an enabled payment method and places the order.

## 7. Order Management

When a customer places an order:

1. The application prepares the order information.
2. The order is saved in the Firestore `orders` collection.
3. The initial order status is `pending`.
4. The order becomes available for administrative management.
5. The notification workflow can inform the customer about the order.

The administrator application provides order management functionality.

The exact order status values and administrative status-transition rules should be verified against the current implementation.

## 8. Notification System

ZAFRAN uses Firebase Cloud Messaging (FCM) for push notifications.

### 8.1 Device Token

The customer's FCM token is saved in:

`users/{uid}.fcmToken`

This token identifies the device that should receive push notifications.

### 8.2 Notification Data

The `notifications` collection stores notification records.

Known fields include:

- `id`
- `userId`
- `title`
- `message`
- `type`
- `referenceId`
- `isRead`
- `createdAt`

### 8.3 Customer Notifications

The customer notification workflow supports order-related notifications, including:

- Order placed.
- Order confirmed.

The notification screen is accessible through the customer profile drawer.

## 9. Backend API

ZAFRAN includes an Express.js backend.

Known backend entry point:

`backend/server.js`

The backend uses Firebase Admin SDK for server-side Firebase operations.

**Development port:** `3000`

The backend participates in the application's notification workflow.

The complete API route list, request formats, authentication requirements, and deployment configuration should be documented after reviewing the current `server.js` implementation.

## 10. Admin Application Workflow

The admin application is a separate Flutter project.

It uses the same Firebase project as the customer application.

### 10.1 Admin Authentication

1. Administrator signs in.
2. Firebase Authentication verifies the account.
3. The application checks the user's admin role.
4. Authorized administrators access the admin dashboard.

### 10.2 Admin Dashboard

The admin navigation includes:

- Dashboard.
- Orders.
- Products.
- Customers.
- Notifications.
- Settings.

### 10.3 Product Management

Administrators can manage product information, including:

- Product name.
- Price.
- Category.
- Description.
- Product image.
- Add-ons.

Product information is stored in the Firestore `products` collection.

### 10.4 Customer Management

The admin application retrieves customer information from the `users` collection.

It provides a customer management interface.

### 10.5 Admin Notifications

The admin application uses Firebase Cloud Messaging to support its notification functionality.

The administrator device's FCM token is saved through the admin notification setup.

## 11. Security and Configuration

The applications use Firebase Authentication and Firebase services.

Important security considerations:

- Do not store Firebase service account private keys inside Flutter applications.
- Do not commit API secrets or credentials to GitHub.
- Configure Firestore security rules to restrict access according to user roles.
- Restrict administrator operations to authorized accounts.
- Validate order and payment-related information on trusted server-side systems where required.
- Protect backend endpoints against unauthorized requests.

The current Firestore security rules and backend authentication configuration should be reviewed and documented separately.

## 12. RAG Chatbot Integration

A future AI chatbot can be integrated into the ZAFRAN customer application.

The chatbot can use Retrieval-Augmented Generation (RAG) to answer customer questions using ZAFRAN's approved documentation and product information.

### 12.1 Proposed Technologies

| Technology | Purpose |
|---|---|
| Python | AI backend development |
| FastAPI | Chatbot API |
| Ollama | Local language model execution |
| Qwen | Language model |
| ChromaDB | Vector database |
| Embeddings | Convert text into numerical vectors |
| RAG | Retrieve relevant information before generating answers |

### 12.2 Proposed RAG Workflow

1. Prepare ZAFRAN documentation and approved product information.
2. Divide the documents into smaller text chunks.
3. Generate embeddings for each chunk.
4. Store the chunks and embeddings in ChromaDB.
5. Receive a customer's question through the chatbot API.
6. Search ChromaDB for relevant information.
7. Send the retrieved information and customer question to the language model.
8. Return the generated answer to the customer.

### 12.3 Possible Chatbot Use Cases

- Product information.
- Product prices.
- Available add-ons.
- Delivery and pickup information.
- Ordering instructions.
- Payment information.
- General application assistance.

The chatbot should use verified and up-to-date information. It should not invent product availability, delivery charges, order statuses, or payment policies.

## 13. Information Requiring Further Verification

The following details should be checked against the current source code and Firebase configuration before this document is treated as a complete technical reference:

- Exact Firestore document schemas for every collection.
- Current Firestore security rules.
- Exact backend API routes and request formats.
- Backend deployment and hosting configuration.
- Enabled payment methods.
- Actual delivery fee and tax rate.
- Exact order status transitions.
- Current notification trigger implementation.
- Google Maps API configuration.
- Production environment configuration.

## 14. Documentation Maintenance

Update this document whenever important technical changes are made to:

- Flutter applications.
- Firebase collections or document structures.
- Backend APIs.
- Authentication and authorization.
- Checkout and order processing.
- Notification workflows.
- Google Maps and location services.
- RAG chatbot integration.

Keep technical documentation synchronized with the actual application implementation.