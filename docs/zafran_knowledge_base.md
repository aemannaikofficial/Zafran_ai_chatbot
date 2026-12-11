# ZAFRAN – Customer Knowledge Base

## 1. About ZAFRAN

ZAFRAN is a food delivery platform that offers customers a range of food products through a mobile application.

ZAFRAN operates as a restaurant with online ordering. Customers can explore the menu, select food items, customize orders using available add-ons, and place orders through the mobile application.

Customers can choose between delivery and pickup, manage saved addresses, select available payment methods, and receive order-related notifications.

### 1.1 Main Services

- Browse available food products.
- Explore food categories.
- View product descriptions and prices.
- Customize products using available add-ons.
- Add products to the shopping cart.
- Place delivery or pickup orders.
- Manage saved delivery addresses.
- Select available payment methods.
- Receive order-related notifications.

### 1.2 Ordering Options

ZAFRAN supports two ordering modes:

**Delivery:** Customers can place orders for delivery within the supported service area.

**Pickup:** Customers can place orders for pickup. Pickup orders do not include a delivery fee.

### 1.3 Purpose of This Document

This document provides customer-facing information about ZAFRAN products, menu categories, ordering, delivery, pickup, payments, and customer services.

It will also serve as a knowledge source for the ZAFRAN AI chatbot using Retrieval-Augmented Generation (RAG).

---

## 2. Menu and Products

ZAFRAN currently has four menu categories in the provided menu data:

1. Burgers
2. BBQ
3. Desi
4. Italian

All prices in this document are expressed in Pakistani Rupees (PKR).

### 2.1 Burgers

#### Zafrani Beef Burger

- Category: Burgers
- Price: PKR 599
- Rating: 4.8/5
- Description: A juicy beef burger prepared with Zafran's special spices, fresh lettuce, cheese, and signature sauce.

**Available Add-ons:**

| Add-on | Additional Price |
|---|---:|
| Extra Cheese | PKR 100 |
| Extra Beef Patty | PKR 250 |
| Jalapeños | PKR 60 |
| Extra Sauce | PKR 50 |
| Fried Egg | PKR 100 |
| Extra Lettuce | PKR 40 |
| Onion Rings | PKR 120 |
| Mushrooms | PKR 80 |
| Olives | PKR 70 |
| Fries | PKR 150 |

#### Chicken Cheese Burger

- Category: Burgers
- Price: PKR 799
- Rating: 4.5/5
- Description: Crispy chicken fillet layered with melted cheese, fresh vegetables, and creamy signature sauce.

**Available Add-ons:**

| Add-on | Additional Price |
|---|---:|
| Extra Cheese | PKR 100 |
| Extra Chicken Patty | PKR 220 |
| Jalapeños | PKR 60 |
| Extra Mayo | PKR 50 |
| Garlic Sauce | PKR 50 |
| Fried Egg | PKR 100 |
| Mushrooms | PKR 80 |
| Olives | PKR 70 |
| Onion Rings | PKR 120 |
| Fries | PKR 150 |

### 2.2 BBQ

#### Chicken Tikka

- Category: BBQ
- Price: PKR 699
- Rating: 4.9/5
- Description: Tender chicken pieces marinated in traditional spices and grilled to perfection over a hot flame.

**Available Add-ons:**

| Add-on | Additional Price |
|---|---:|
| Extra Chicken | PKR 200 |
| Extra Tikka Pieces | PKR 180 |
| Raita | PKR 80 |
| Mint Chutney | PKR 60 |
| Spicy Sauce | PKR 50 |
| Garlic Sauce | PKR 50 |
| Extra Salad | PKR 70 |
| Fries | PKR 150 |
| Naan | PKR 100 |
| Cheese | PKR 100 |

### 2.3 Desi

#### Chicken Biryani

- Category: Desi
- Price: PKR 450
- Rating: 4.9/5
- Description: Fragrant basmati rice layered with tender chicken, aromatic spices, saffron, and traditional herbs.

**Available Add-ons:**

| Add-on | Additional Price |
|---|---:|
| Extra Chicken | PKR 200 |
| Extra Rice | PKR 100 |
| Raita | PKR 80 |
| Salad | PKR 60 |
| Spicy Salan | PKR 70 |
| Extra Masala | PKR 50 |
| Fried Onions | PKR 60 |
| Boiled Egg | PKR 80 |
| Naan | PKR 100 |
| Pickle | PKR 40 |

### 2.4 Italian

#### Chicken Alfredo

- Category: Italian
- Price: PKR 799
- Rating: 4.7/5
- Description: Creamy Alfredo pasta tossed with tender chicken, parmesan cheese, herbs, and a rich white sauce.

**Available Add-ons:**

| Add-on | Additional Price |
|---|---:|
| Extra Chicken | PKR 200 |
| Extra Cheese | PKR 100 |
| Parmesan Cheese | PKR 120 |
| Mushrooms | PKR 80 |
| Olives | PKR 70 |
| Garlic Bread | PKR 150 |
| Extra Alfredo Sauce | PKR 100 |
| Jalapeños | PKR 60 |
| Fried Chicken | PKR 180 |
| Mozzarella | PKR 120 |

---

## 3. Delivery Information

### 3.1 Delivery Area

ZAFRAN currently restricts delivery orders to the configured delivery service area.

The configured delivery area is Gulberg.

Customers must select an address within the supported service area to place a delivery order.

### 3.2 Delivery Charges

Delivery charges are determined by the delivery fee configured in the application.

The exact delivery fee must be verified from the current Firebase configuration.

### 3.3 Delivery Availability

Delivery availability depends on the customer's selected address and whether the address is within the supported delivery area.

---

## 4. Pickup Information

ZAFRAN supports pickup orders.

- Customers can select pickup instead of delivery.
- Pickup orders do not include a delivery fee.
- Customers can place pickup orders through the mobile application.

The pickup restaurant address and collection instructions need to be confirmed.

---

## 5. Ordering Process

Customers can place orders through the ZAFRAN mobile application.

### 5.1 Steps to Place an Order

1. Open the ZAFRAN application.
2. Browse the available menu.
3. Select a food product.
4. Choose available add-ons if required.
5. Add the product to the cart.
6. Review the cart and order subtotal.
7. Select delivery or pickup.
8. Select an available payment method.
9. Add optional order notes if required.
10. Submit the order.

### 5.2 Order Creation

After a customer submits an order, the order is saved in the ordering system.

Newly created orders are assigned an initial status of `pending`.

---

## 6. Payment Methods

ZAFRAN displays payment methods that are currently enabled in the application.

Customers can select an available payment method during checkout.

The exact enabled payment options and their instructions must be verified against the current application configuration.

---

## 7. Order Tracking and Notifications

Customers can view their orders through the application.

ZAFRAN supports order-related notifications.

Customers may receive notifications when an order is placed and when it is confirmed.

Notification availability depends on the order workflow and notification configuration.

---

## 8. Frequently Asked Questions

### Q1. What is ZAFRAN?

ZAFRAN is a food delivery platform that offers customers a range of food products through a mobile application.

### Q2. What food categories are available?

The provided menu data contains Burgers, BBQ, Desi, and Italian categories.

### Q3. Can I customize my food order?

Yes. Customers can select available add-ons for products that support customization.

### Q4. Does ZAFRAN offer delivery?

Yes. ZAFRAN supports delivery within its configured delivery service area.

### Q5. Does ZAFRAN offer pickup?

Yes. Customers can select pickup when placing an order.

### Q6. Is there a delivery fee for pickup orders?

No. Pickup orders do not include a delivery fee.

### Q7. Can I add special instructions to my order?

Yes. Customers can enter optional order notes during checkout.

### Q8. What happens after I place an order?

The order is saved with an initial pending status and proceeds through the order workflow.

---


## 9. Information Requiring Confirmation

The following information must be verified before the AI chatbot provides definitive answers to customers.

### Estimated Preparation and Delivery Times

- Estimated food preparation times must be confirmed.
- Estimated delivery times must be confirmed.
- The chatbot must not invent or assume delivery estimates.
- If a customer asks when their order will arrive, the chatbot must not provide an unverified ETA.
- The chatbot must not claim to have access to live delivery progress or the driver's location unless that capability is explicitly implemented and connected.

### Other Information Requiring Confirmation

- Current product availability.
- Current product prices and add-on prices.
- Exact delivery fee.
- Applicable tax rate.
- Pickup restaurant address.
- Enabled payment methods.
- Payment instructions.
- Cancellation and refund policies.
- Customer support contact details.

---

## 10. Knowledge Base Maintenance

This document should be updated whenever ZAFRAN changes its products, prices, categories, delivery rules, payment options, or customer services.

The chatbot should use the latest verified information when answering customer questions.