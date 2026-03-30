# Prameela_Ecommerce_Order_Engine_Hackathon
Distributed E-Commerce Order Engine
📌 Project Overview

The Distributed E-Commerce Order Engine is a scalable, menu-driven backend system designed to simulate real-world e-commerce platforms such as Amazon or Flipkart. This project focuses on handling complex backend operations including inventory management, multi-user cart handling, order processing, payment simulation, and failure recovery.

The system is built to mimic real-world challenges like concurrent users, stock conflicts, transactional consistency, and system failures, ensuring a robust and reliable order processing pipeline.

🎯 Objective

To design and implement a fault-tolerant and consistent backend engine that:

Manages products and inventory efficiently
Handles multiple users and carts simultaneously
Prevents overselling using stock reservation
Ensures atomic order processing
Simulates real-world failures and recovery mechanisms
Maintains data integrity across all operations
🚀 Key Features
🧾 Product & Inventory Management
Add, update, and view products
Unique product ID enforcement
Real-time stock tracking
Low stock alerts
👥 Multi-User Cart System
Independent carts for each user
Add, remove, and update items
Cart synchronized with inventory
🔒 Stock Reservation System
Reserve stock when added to cart
Release stock when removed or expired
Prevent overselling
⚡ Concurrency Handling
Simulates multiple users accessing the same product
Implements locking mechanisms to ensure consistency
📦 Order Processing Engine
Converts cart into order
Atomic transactions (all-or-nothing execution)
Order lifecycle management
💳 Payment Simulation
Simulates success and failure scenarios
Automatic rollback on failure
🔁 Transaction Rollback
Restores system state if any step fails
Ensures data consistency
🔄 Order State Machine
Handles valid transitions:
CREATED → PENDING → PAID → SHIPPED → DELIVERED
Prevents invalid state changes
🎁 Discount & Coupon Engine
Rule-based discounts
Coupon code support (SAVE10, FLAT200)
Validates combinations
⚠️ Inventory Alert System
Detects low-stock items
Prevents purchase of out-of-stock products
❌ Order Cancellation & Returns
Cancel orders with stock restoration
Partial returns with refund handling
📡 Event-Driven Architecture
Simulated event queue (ORDER_CREATED, PAYMENT_SUCCESS, etc.)
Sequential execution with failure handling
⏳ Reservation Expiry
Auto-release of reserved stock after timeout
🧾 Audit Logging
Immutable logs for all actions
Tracks user activities and system events
🛡️ Fraud Detection
Flags suspicious activity
Detects rapid or high-value orders
💥 Failure Injection System
Random failure simulation (payment, inventory, orders)
Tests system resilience
🔁 Idempotency Handling
Prevents duplicate orders from repeated requests
🧩 Microservice Simulation
Modular design with separate services:
Product Service
Cart Service
Order Service
Payment Service
🏗️ Design Approach

The system is designed using modular and loosely coupled architecture, simulating microservices within a CLI-based application.

Key design principles:

Separation of concerns (services-based structure)
Atomic transactions for order processing
Concurrency control using locks
Event-driven workflow simulation
Fault tolerance with rollback mechanisms
⚙️ Tech Stack (Example – you can modify)
Language: Python
Data Structures: Dictionaries, Lists, Queues
Concepts Used:
OOP (Object-Oriented Programming)
Multithreading / Concurrency
Transactions & Rollbacks
Event-driven design
📌 Assumptions
CLI-based simulation (no UI)
In-memory data storage (no database)
Users are pre-defined or dynamically created
Payment gateway is simulated
▶️ How to Run
# Clone the repository
git clone https://github.com/prameela-k/Prameela_Ecommerce_Order_Engine_Hackathon.git

# Navigate to project folder
cd Prameela_Ecommerce_Order_Engine_Hackathon
# Run the application
python main.py
