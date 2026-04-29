# Database Schema — Entity Relationship Description

## Tables & Relationships

### users (extends Django auth)
```
users
├── id              UUID PK
├── email           VARCHAR(254) UNIQUE NOT NULL
├── first_name      VARCHAR(150)
├── last_name       VARCHAR(150)
├── role            ENUM('admin','manager','staff') DEFAULT 'staff'
├── phone           VARCHAR(20)
├── avatar          VARCHAR(255)  -- S3 path
├── is_active       BOOLEAN DEFAULT true
├── created_at      TIMESTAMP
├── updated_at      TIMESTAMP
```

### crm_customers
```
crm_customers
├── id              UUID PK
├── company_name    VARCHAR(255)
├── contact_name    VARCHAR(255) NOT NULL
├── email           VARCHAR(254)
├── phone           VARCHAR(20)
├── address         TEXT
├── lead_status     ENUM('new','contacted','qualified','proposal','won','lost')
├── lead_source     VARCHAR(100)
├── notes           TEXT
├── assigned_to     FK → users.id (nullable)
├── created_at      TIMESTAMP
├── updated_at      TIMESTAMP
```

### crm_interactions
```
crm_interactions
├── id              UUID PK
├── customer_id     FK → crm_customers.id CASCADE
├── user_id         FK → users.id
├── type            ENUM('call','email','meeting','note')
├── subject         VARCHAR(255)
├── description     TEXT
├── interaction_at  TIMESTAMP
├── created_at      TIMESTAMP
```

### inventory_categories
```
inventory_categories
├── id              UUID PK
├── name            VARCHAR(100) UNIQUE NOT NULL
├── description     TEXT
├── parent_id       FK → inventory_categories.id (self-ref, nullable)
├── created_at      TIMESTAMP
```

### inventory_products
```
inventory_products
├── id              UUID PK
├── sku             VARCHAR(50) UNIQUE NOT NULL
├── name            VARCHAR(255) NOT NULL
├── description     TEXT
├── category_id     FK → inventory_categories.id (nullable)
├── unit_price      DECIMAL(12,2) NOT NULL
├── cost_price      DECIMAL(12,2) NOT NULL
├── stock_quantity  INTEGER DEFAULT 0
├── low_stock_threshold INTEGER DEFAULT 10
├── is_active       BOOLEAN DEFAULT true
├── tax_rate        DECIMAL(5,2) DEFAULT 0.00
├── created_at      TIMESTAMP
├── updated_at      TIMESTAMP

INDEX idx_products_sku ON sku
INDEX idx_products_category ON category_id
```

### sales_orders
```
sales_orders
├── id              UUID PK
├── order_number    VARCHAR(50) UNIQUE NOT NULL
├── customer_id     FK → crm_customers.id
├── created_by      FK → users.id
├── status          ENUM('draft','confirmed','shipped','completed','cancelled')
├── subtotal        DECIMAL(12,2)
├── tax_amount      DECIMAL(12,2)
├── total           DECIMAL(12,2)
├── notes           TEXT
├── order_date      DATE
├── due_date        DATE
├── created_at      TIMESTAMP
├── updated_at      TIMESTAMP
```

### sales_order_items
```
sales_order_items
├── id              UUID PK
├── order_id        FK → sales_orders.id CASCADE
├── product_id      FK → inventory_products.id
├── quantity        INTEGER NOT NULL
├── unit_price      DECIMAL(12,2) NOT NULL
├── tax_rate        DECIMAL(5,2) DEFAULT 0.00
├── line_total      DECIMAL(12,2) NOT NULL
```

### sales_invoices
```
sales_invoices
├── id              UUID PK
├── invoice_number  VARCHAR(50) UNIQUE NOT NULL
├── order_id        FK → sales_orders.id (nullable)
├── customer_id     FK → crm_customers.id
├── issued_by       FK → users.id
├── status          ENUM('draft','sent','paid','overdue','cancelled')
├── subtotal        DECIMAL(12,2)
├── tax_amount      DECIMAL(12,2)
├── total           DECIMAL(12,2)
├── issued_date     DATE
├── due_date        DATE
├── paid_date       DATE (nullable)
├── pdf_path        VARCHAR(255)  -- S3 path
├── created_at      TIMESTAMP
├── updated_at      TIMESTAMP
```

### sales_payments
```
sales_payments
├── id              UUID PK
├── invoice_id      FK → sales_invoices.id CASCADE
├── amount          DECIMAL(12,2) NOT NULL
├── method          ENUM('cash','card','bank_transfer','online','other')
├── reference       VARCHAR(100)
├── paid_at         TIMESTAMP
├── created_at      TIMESTAMP
```

### expenses_entries
```
expenses_entries
├── id              UUID PK
├── category        VARCHAR(100) NOT NULL
├── description     TEXT NOT NULL
├── amount          DECIMAL(12,2) NOT NULL
├── expense_date    DATE NOT NULL
├── receipt_path    VARCHAR(255)  -- S3 path
├── submitted_by    FK → users.id
├── approved_by     FK → users.id (nullable)
├── status          ENUM('pending','approved','rejected')
├── notes           TEXT
├── created_at      TIMESTAMP
├── updated_at      TIMESTAMP
```

## Relationships Summary

```
users ──────┬──< crm_interactions
            ├──< crm_customers.assigned_to
            ├──< sales_orders.created_by
            ├──< sales_invoices.issued_by
            ├──< expenses_entries.submitted_by
            └──< expenses_entries.approved_by

crm_customers ──┬──< crm_interactions
                ├──< sales_orders
                └──< sales_invoices

inventory_categories ──< inventory_products
                       └──< inventory_categories (self-ref)

inventory_products ──< sales_order_items

sales_orders ──┬──< sales_order_items
               └──< sales_invoices

sales_invoices ──< sales_payments
```
