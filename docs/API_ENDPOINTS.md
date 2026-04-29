# RESTful API Endpoints

## Authentication
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/auth/login/` | Login (email + password → JWT) |
| POST | `/api/v1/auth/logout/` | Logout (blacklist refresh token) |
| POST | `/api/v1/auth/token/refresh/` | Refresh access token |
| GET | `/api/v1/auth/me/` | Get current user profile |
| POST | `/api/v1/auth/change_password/` | Change password |

## Users (Admin only)
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/users/` | List all users |
| POST | `/api/v1/users/` | Create user |
| GET | `/api/v1/users/{id}/` | Get user |
| PUT | `/api/v1/users/{id}/` | Update user |
| DELETE | `/api/v1/users/{id}/` | Delete user |

## CRM
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/crm/customers/` | List customers (filter by `lead_status`, `assigned_to`, `lead_source`) |
| POST | `/api/v1/crm/customers/` | Create customer |
| GET | `/api/v1/crm/customers/{id}/` | Customer detail + interactions |
| PUT | `/api/v1/crm/customers/{id}/` | Update customer |
| DELETE | `/api/v1/crm/customers/{id}/` | Delete customer |
| GET | `/api/v1/crm/customers/pipeline/` | Lead pipeline summary |
| GET | `/api/v1/crm/interactions/` | List interactions |
| POST | `/api/v1/crm/interactions/` | Log interaction (call/email/meeting/note) |
| GET | `/api/v1/crm/interactions/{id}/` | Interaction detail |

## Inventory
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/inventory/categories/` | List categories |
| POST | `/api/v1/inventory/categories/` | Create category |
| GET | `/api/v1/inventory/categories/{id}/` | Category detail |
| PUT | `/api/v1/inventory/categories/{id}/` | Update category |
| DELETE | `/api/v1/inventory/categories/{id}/` | Delete category |
| GET | `/api/v1/inventory/products/` | List products (filter by `category`, `is_active`) |
| POST | `/api/v1/inventory/products/` | Create product |
| GET | `/api/v1/inventory/products/{id}/` | Product detail (includes margin) |
| PUT | `/api/v1/inventory/products/{id}/` | Update product |
| DELETE | `/api/v1/inventory/products/{id}/` | Delete product |
| GET | `/api/v1/inventory/products/low_stock/` | Low-stock alerts |
| GET | `/api/v1/inventory/products/summary/` | Inventory value summary |

## Sales & Invoicing
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/sales/orders/` | List orders |
| POST | `/api/v1/sales/orders/` | Create order |
| GET | `/api/v1/sales/orders/{id}/` | Order detail + line items |
| PUT | `/api/v1/sales/orders/{id}/` | Update order |
| DELETE | `/api/v1/sales/orders/{id}/` | Delete order |
| POST | `/api/v1/sales/orders/{id}/confirm/` | Confirm order (deducts stock) |
| GET | `/api/v1/sales/invoices/` | List invoices |
| POST | `/api/v1/sales/invoices/` | Create invoice |
| GET | `/api/v1/sales/invoices/{id}/` | Invoice detail |
| POST | `/api/v1/sales/invoices/{id}/mark_paid/` | Mark invoice as paid |
| GET | `/api/v1/sales/payments/` | List payments |
| POST | `/api/v1/sales/payments/` | Record payment |

## Expenses
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/expenses/` | List expenses |
| POST | `/api/v1/expenses/` | Submit expense |
| GET | `/api/v1/expenses/{id}/` | Expense detail |
| PUT | `/api/v1/expenses/{id}/` | Update expense |
| DELETE | `/api/v1/expenses/{id}/` | Delete expense |
| POST | `/api/v1/expenses/{id}/approve/` | Approve expense (Manager+) |
| POST | `/api/v1/expenses/{id}/reject/` | Reject expense (Manager+) |
| GET | `/api/v1/expenses/summary/` | Monthly expense summary |

## Dashboard
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/dashboard/` | KPI overview (sales, revenue, expenses, customers, inventory) |

## Docs
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/schema/` | OpenAPI schema (JSON) |
| GET | `/api/docs/` | Swagger UI |
