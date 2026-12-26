# 🗄️ Database Tables & Data Dictionary
### **Vijayraj Gems & Jewellery Shop Management System**
**Database Name:** `vijayraj_jewellery`  
**Engine:** MySQL 8.0+ / InnoDB / `utf8mb4_unicode_ci`  

---

## 📌 Table of Contents
1. [Database Overview](#1-database-overview)
2. [Data Dictionary (Table Schemas)](#2-data-dictionary-table-schemas)
   - [1. `users`](#1-users-table)
   - [2. `products`](#2-products-table)
   - [3. `customers`](#3-customers-table)
   - [4. `invoices`](#4-invoices-table)
   - [5. `invoice_items`](#5-invoice_items-table)
   - [6. `metal_rates`](#6-metal_rates-table)
3. [Foreign Key Relationships](#3-foreign-key-relationships)
4. [Database Views](#4-database-views)
5. [Stored Procedures & Triggers](#5-stored-procedures--triggers)
6. [Sample Data Tables](#6-sample-data-tables)

---

## 1. Database Overview

| # | Table Name | Purpose / Function | Primary Key | Foreign Keys | Estimated Rows |
|:-:|:---|:---|:---:|:---|:---:|
| 1 | **`users`** | Store employee credentials, roles (`admin`, `manager`, `staff`), and contact info | `id` | None | 50 |
| 2 | **`products`** | Master inventory for jewelry items, metals, stones, weight, purity, price & stock | `id` | None | 50 |
| 3 | **`customers`** | Customer registry with phone, address, and accumulated loyalty points | `id` | None | 50 |
| 4 | **`invoices`** | Sales transaction records including discount, 3% GST, payment method, and totals | `id` | `customer_id`, `user_id` | 55+ |
| 5 | **`invoice_items`** | Individual item details for each billing invoice (quantity, price, line total) | `id` | `invoice_id`, `product_id` | 100+ |
| 6 | **`metal_rates`** | Daily market benchmark rates per gram for Gold (24K/22K), Silver, and Platinum | `id` | None | 55+ |

---

## 2. Data Dictionary (Table Schemas)

### 1. `users` Table
> Stores credentials, role permissions, and profile information for administrators, managers, and sales personnel.

| Column Name | Data Type | Nullable | Default | Key / Index | Constraints / Validation | Description |
|:---|:---|:---:|:---:|:---:|:---|:---|
| `id` | `INT` | ❌ No | *AUTO_INCREMENT* | **PK** | — | Unique user identifier |
| `full_name` | `VARCHAR(100)` | ❌ No | *None* | — | — | Full legal name of staff |
| `username` | `VARCHAR(50)` | ❌ No | *None* | **UNIQUE** | Case-sensitive lookup | Login credential username |
| `password_hash` | `VARCHAR(255)` | ❌ No | *None* | — | PBKDF2 / SHA-256 | Secure hashed password |
| `role` | `ENUM('admin','manager','staff')` | ❌ No | `'staff'` | `INDEX` | Restricted set | System authorization role |
| `phone` | `VARCHAR(15)` | ✔️ Yes | `NULL` | — | Valid mobile string | Contact telephone number |
| `email` | `VARCHAR(100)` | ✔️ Yes | `NULL` | — | RFC standard email | Work / personal email address |
| `salary` | `DECIMAL(12,2)` | ✔️ Yes | `0.00` | — | `salary >= 0` | Monthly compensation amount (₹) |
| `joined_date` | `DATE` | ✔️ Yes | `CURRENT_DATE` | — | — | Employment commencement date |
| `is_active` | `TINYINT(1)` | ❌ No | `1` | `INDEX` | `0` or `1` | Status flag (`1`=Active, `0`=Suspended) |

---

### 2. `products` Table
> Master inventory catalog holding jewelry specifications, purity, weight, pricing, and stock levels.

| Column Name | Data Type | Nullable | Default | Key / Index | Constraints / Validation | Description |
|:---|:---|:---:|:---:|:---:|:---|:---|
| `id` | `INT` | ❌ No | *AUTO_INCREMENT* | **PK** | — | Internal product serial ID |
| `product_code` | `VARCHAR(20)` | ❌ No | *None* | **UNIQUE** | Format: `P101`, `P102`... | Unique Stock Keeping Unit (SKU) |
| `name` | `VARCHAR(150)` | ❌ No | *None* | — | — | Item title / product name |
| `category` | `ENUM('Gold','Silver','Diamond','Platinum','Gems')` | ❌ No | *None* | `INDEX` | Restricted set | Primary jewelry category |
| `purity` | `VARCHAR(20)` | ✔️ Yes | `NULL` | — | `24K`, `22K`, `18K`, `925`, `VVS1`, etc. | Metal purity grade / stone rating |
| `weight_grams` | `DECIMAL(10,3)` | ✔️ Yes | `0.000` | — | Gross mass in grams | Item weight up to milligram precision |
| `making_charge` | `DECIMAL(12,2)` | ✔️ Yes | `0.00` | — | ₹ value | Crafting / artisan making charges |
| `price` | `DECIMAL(14,2)` | ❌ No | *None* | — | `CHECK (price >= 0)` | Base retail selling price (₹) |
| `stock_qty` | `INT` | ❌ No | `0` | `INDEX` | `CHECK (stock_qty >= 0)` | Quantity currently in stock |
| `reorder_level` | `INT` | ❌ No | `5` | — | `CHECK (reorder_level >= 0)` | Threshold below which low-stock triggers |
| `design_code` | `VARCHAR(30)` | ✔️ Yes | `NULL` | — | e.g. `GR-001`, `DN-001` | Catalog design reference code |
| `description` | `TEXT` | ✔️ Yes | `NULL` | — | — | Detailed item specifications & notes |

---

### 3. `customers` Table
> Client records including contact details, addresses, and accumulated loyalty points.

| Column Name | Data Type | Nullable | Default | Key / Index | Constraints / Validation | Description |
|:---|:---|:---:|:---:|:---:|:---|:---|
| `id` | `INT` | ❌ No | *AUTO_INCREMENT* | **PK** | — | Unique customer identifier |
| `customer_code` | `VARCHAR(20)` | ❌ No | *None* | **UNIQUE** | Format: `C01`, `C02`... | Customer membership identifier |
| `name` | `VARCHAR(100)` | ❌ No | *None* | `INDEX` | — | Customer full name |
| `phone` | `VARCHAR(15)` | ❌ No | *None* | **UNIQUE** | 10-digit mobile number | Primary contact telephone |
| `email` | `VARCHAR(100)` | ✔️ Yes | `NULL` | — | Optional email | Customer email address |
| `address` | `TEXT` | ✔️ Yes | `NULL` | — | — | Street / billing / shipping address |
| `city` | `VARCHAR(50)` | ✔️ Yes | `NULL` | `INDEX` | — | Customer city (Pune, Mumbai, etc.) |
| `loyalty_points`| `INT` | ❌ No | `0` | — | `CHECK (loyalty_points >= 0)` | Reward points earned from orders |
| `created_at` | `DATETIME` | ✔️ Yes | `CURRENT_TIMESTAMP` | — | — | Registration timestamp |

---

### 4. `invoices` Table
> Financial sales ledger storing order dates, tax computation, discount values, and payment instruments.

| Column Name | Data Type | Nullable | Default | Key / Index | Constraints / Validation | Description |
|:---|:---|:---:|:---:|:---:|:---|:---|
| `id` | `INT` | ❌ No | *AUTO_INCREMENT* | **PK** | — | Internal transaction ID |
| `invoice_no` | `VARCHAR(30)` | ❌ No | *None* | **UNIQUE** | Format: `INV-YYYYMMDD-XXXX` | Formatted invoice bill number |
| `customer_id` | `INT` | ❌ No | *None* | **FK** | &rarr; `customers(id)` | Customer purchasing the items |
| `user_id` | `INT` | ❌ No | *None* | **FK** | &rarr; `users(id)` | Sales staff / cashier who processed bill |
| `invoice_date` | `DATETIME` | ✔️ Yes | `CURRENT_TIMESTAMP` | `INDEX` | — | Timestamp when invoice was generated |
| `subtotal` | `DECIMAL(14,2)` | ❌ No | `0.00` | — | ₹ sum of line items | Total before discounts and tax |
| `discount_percent`| `DECIMAL(5,2)` | ❌ No | `0.00` | — | `CHECK (0 <= discount <= 100)` | Promotional percentage discount applied |
| `gst_percent` | `DECIMAL(5,2)` | ❌ No | `3.00` | — | `CHECK (gst_percent >= 0)` | Statutory jewelry GST (standard 3%) |
| `gst_amount` | `DECIMAL(14,2)` | ❌ No | `0.00` | — | ₹ value of GST | Computed tax: `(subtotal - disc) * 3%` |
| `grand_total` | `DECIMAL(14,2)` | ❌ No | `0.00` | — | Final payable amount | `(subtotal - discount) + gst_amount` |
| `payment_mode` | `ENUM('Cash','Card','UPI')` | ❌ No | `'Cash'` | — | Mode of settlement | Payment channel used by customer |

---

### 5. `invoice_items` Table
> Line items linking products sold in each invoice, keeping historical unit pricing.

| Column Name | Data Type | Nullable | Default | Key / Index | Constraints / Validation | Description |
|:---|:---|:---:|:---:|:---:|:---|:---|
| `id` | `INT` | ❌ No | *AUTO_INCREMENT* | **PK** | — | Unique line item identifier |
| `invoice_id` | `INT` | ❌ No | *None* | **FK**, `INDEX` | &rarr; `invoices(id)` | Parent invoice reference |
| `product_id` | `INT` | ❌ No | *None* | **FK**, `INDEX` | &rarr; `products(id)` | Product item purchased |
| `quantity` | `INT` | ❌ No | `1` | — | `CHECK (quantity > 0)` | Units purchased |
| `unit_price` | `DECIMAL(14,2)` | ❌ No | *None* | — | Unit price at transaction | Price per unit at moment of sale (₹) |
| `line_total` | `DECIMAL(14,2)` | ❌ No | *None* | — | `quantity * unit_price` | Net row item total (₹) |

---

### 6. `metal_rates` Table
> Daily tracking of gold, silver, and platinum rates per gram.

| Column Name | Data Type | Nullable | Default | Key / Index | Constraints / Validation | Description |
|:---|:---|:---:|:---:|:---:|:---|:---|
| `id` | `INT` | ❌ No | *AUTO_INCREMENT* | **PK** | — | Rate record ID |
| `rate_date` | `DATE` | ❌ No | *None* | `INDEX` | — | Effective market date |
| `metal` | `VARCHAR(30)` | ❌ No | *None* | **UQ** (with date) | e.g. `'Gold 24K'`, `'Silver'` | Metal type / purity grade |
| `rate_per_gram`| `DECIMAL(12,2)` | ❌ No | *None* | — | `CHECK (rate_per_gram > 0)` | Market spot rate per gram in ₹ |

---

## 3. Foreign Key Relationships

| Source Table (Child) | Foreign Key Column | Target Table (Parent) | Referenced Column | On Delete Action | On Update Action |
|:---|:---|:---|:---|:---:|:---:|
| `invoices` | `customer_id` | `customers` | `id` | `RESTRICT` | `RESTRICT` |
| `invoices` | `user_id` | `users` | `id` | `RESTRICT` | `RESTRICT` |
| `invoice_items` | `invoice_id` | `invoices` | `id` | `CASCADE` | `RESTRICT` |
| `invoice_items` | `product_id` | `products` | `id` | `RESTRICT` | `RESTRICT` |

---

## 4. Database Views

| View Name | Source Tables | Purpose | Exposed Columns |
|:---|:---|:---|:---|
| **`v_low_stock`** | `products` | Fast query for items needing reorder | `id`, `product_code`, `name`, `category`, `stock_qty`, `reorder_level` |
| **`v_daily_sales`** | `invoices` | Aggregated daily transaction volume & revenue | `sale_date`, `total_invoices`, `total_revenue` |
| **`v_monthly_sales`** | `invoices` | Monthly revenue trends and bill counts | `sale_year`, `sale_month`, `month_label`, `total_invoices`, `total_revenue` |
| **`v_top_products`** | `invoice_items`, `products` | Best-selling products ranked by sales count | `id`, `product_code`, `name`, `category`, `total_qty_sold`, `total_revenue` |
| **`v_sales_by_category`** | `invoice_items`, `products`, `invoices` | Category turnover breakdown (Gold, Diamond, etc.) | `category`, `total_invoices`, `total_qty_sold`, `total_revenue` |
| **`v_sales_by_payment_mode`** | `invoices` | Breakdown by payment channel (Cash, UPI, Card) | `payment_mode`, `total_invoices`, `total_revenue` |
| **`v_customer_purchase_history`** | `customers`, `invoices` | Complete customer purchase ledger | `customer_id`, `customer_code`, `customer_name`, `phone`, `loyalty_points`, `invoice_id`, `invoice_no`, `invoice_date`, `grand_total`, `payment_mode` |

---

## 5. Stored Procedures & Triggers

| Name | Type | Event / Purpose | Description |
|:---|:---:|:---|:---|
| `trg_after_insert_invoice_items` | **Trigger** | `AFTER INSERT ON invoice_items` | Automatically decrements `stock_qty` in `products` table |
| `trg_after_insert_invoices` | **Trigger** | `AFTER INSERT ON invoices` | Awards loyalty points to customer (1 point per ₹1,000 spent) |
| `sp_create_invoice` | **Procedure** | Manual or transactional bill creation | Creates an invoice and handles stock deductions |

---

## 6. Sample Data Tables

### Sample Products
| ID | SKU | Name | Category | Purity | Weight (g) | Making (₹) | Price (₹) | Stock |
|:---:|:---:|:---|:---:|:---:|:---:|:---:|:---:|:---:|
| 1 | `P101` | Gold Ring | Gold | 22K | 8.500 | 3,500.00 | 35,000.00 | 25 |
| 2 | `P102` | Diamond Necklace | Diamond | VVS1 | 45.000 | 150,000.00 | 1,200,000.00 | 8 |
| 3 | `P103` | Silver Bracelet | Silver | 925 | 35.000 | 5,000.00 | 42,000.00 | 30 |
| 4 | `P104` | Gold Earrings | Gold | 22K | 12.000 | 5,500.00 | 55,000.00 | 20 |
| 5 | `P105` | Gemstone Collection | Gems | Natural | 0.000 | 0.00 | 1,525,000.00 | 5 |
| 6 | `P106` | Gold Mangalsutra | Gold | 22K | 18.000 | 8,000.00 | 95,000.00 | 15 |
| 7 | `P107` | Gold Chain (Men) | Gold | 22K | 25.000 | 6,000.00 | 135,000.00 | 12 |
| 8 | `P108` | Gold Pendant | Gold | 18K | 5.500 | 2,500.00 | 28,000.00 | 3 ⚠️ |

### Sample Customers
| ID | Code | Name | Phone | City | Loyalty Pts | Created At |
|:---:|:---:|:---|:---:|:---:|:---:|:---|
| 1 | `C01` | Disha Sherigar | 9876543210 | Pune | 36 | 2024-01-15 10:30 |
| 2 | `C02` | Archita Shelar | 9876000112 | Pune | 1174 | 2024-01-20 11:00 |
| 3 | `C03` | Atharva Tikone | 9123456789 | Pune | 43 | 2024-02-05 09:45 |
| 4 | `C04` | Ramesh Patil | 9823456701 | Pune | 55 | 2024-02-10 14:20 |
| 5 | `C05` | Sunita Deshmukh | 9823456702 | Pune | 1523 | 2024-02-15 16:00 |

### Sample Users
| ID | Username | Role | Full Name | Phone | Salary (₹) | Active |
|:---:|:---|:---:|:---|:---:|:---:|:---:|
| 1 | `admin` | admin | Vijayraj Admin | 9876543001 | 85,000.00 | 1 (Active) |
| 2 | `rohit.mgr` | manager | Rohit Sharma | 9876543002 | 55,000.00 | 1 (Active) |
| 3 | `priya.mgr` | manager | Priya Deshmukh | 9876543003 | 52,000.00 | 1 (Active) |
| 4 | `amit.staff` | staff | Amit Patil | 9876543004 | 30,000.00 | 1 (Active) |
| 5 | `sneha.staff` | staff | Sneha Kulkarni | 9876543005 | 28,000.00 | 1 (Active) |

### Sample Invoices
| Invoice No | Customer | Billed By | Date | Subtotal (₹) | Disc % | GST 3% (₹) | Grand Total (₹) | Mode |
|:---|:---:|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| `INV-20260401-0001` | C01 | amit.staff | 2026-04-01 | 35,000.00 | 0% | 1,050.00 | 36,050.00 | Cash |
| `INV-20260402-0001` | C02 | sneha.staff | 2026-04-02 | 1,200,000.00 | 5% | 34,200.00 | 1,174,200.00 | Card |
| `INV-20260403-0001` | C03 | amit.staff | 2026-04-03 | 42,000.00 | 0% | 1,260.00 | 43,260.00 | UPI |
| `INV-20260405-0001` | C04 | rajesh.staff | 2026-04-05 | 55,000.00 | 2% | 1,617.00 | 55,517.00 | Cash |

### Sample Metal Rates
| Effective Date | Metal Type | Rate per Gram (₹) |
|:---|:---|:---:|
| 2026-09-24 | Gold 24K | ₹8,120.00 |
| 2026-09-24 | Gold 22K | ₹7,443.00 |
| 2026-09-24 | Silver 999 | ₹104.80 |
| 2026-09-24 | Platinum 950 | ₹3,630.00 |
