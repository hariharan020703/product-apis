# Products API

A small REST API to create, read, update and delete products.
Built with FastAPI, SQLAlchemy and SQLite.

## Project files

```
products-api/
├── app/
│   ├── main.py       the API endpoints
│   ├── crud.py       talks to the database
│   ├── schemas.py    what the API accepts and returns
│   ├── models.py     the products table
│   └── database.py   database connection
└── requirements.txt
```

## Setup (PowerShell)

```powershell
cd products-api
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Run

```powershell
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs to try the endpoints in the browser.
The database file `products.db` is created automatically on first run.

## Endpoints

| Method | URL                  | What it does                 |
|--------|----------------------|------------------------------|
| POST   | /api/products        | Create a product             |
| GET    | /api/products        | List products                |
| GET    | /api/products/{id}   | Get one product              |
| PUT    | /api/products/{id}   | Replace a product            |
| DELETE | /api/products/{id}   | Delete a product             |

`GET /api/products` accepts these optional filters:
`min_price`, `max_price`, `search` (part of the name), `skip`, `limit` (1 to 100, default 10).

Example: `/api/products?search=phone&max_price=500`

## Example product

```json
{
  "name": "Phone",
  "description": "A smartphone",
  "price": 299.99,
  "stock": 10
}
```

Rules: `name` is required, `price` must be more than 0, and `stock` cannot be negative.
