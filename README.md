# RD-SQLA Project

This project demonstrates basic usage of SQLAlchemy with SQLite.

## Setup

1.  **Create a virtual environment:**

    ```bash
    python3 -m venv venv
    ```

2.  **Activate the virtual environment:**

    *   On macOS/Linux:
        ```bash
        source venv/bin/activate
        ```
    *   On Windows:
        ```bash
        .\venv\Scripts\activate
        ```

3.  **Install dependencies:**

    ```bash
    pip install sqlalchemy
    ```

## Usage

Run the main script to create the database, populate it with sample data, and perform queries:

```bash
python rd.py
```

This will create a `shop.db` SQLite database file in the current directory.
