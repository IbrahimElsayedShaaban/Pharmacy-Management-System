# PHARMACY

### Pharmacy Management System

## About the Project

PHARMACY is a desktop application developed to simplify and organize daily pharmacy operations. The project provides a graphical interface that helps manage medicine records, monitor inventory, track expiration dates, and maintain medicine reference information.

I developed this project using Python, focusing on building a practical pharmacy management solution with an organized interface and a local database.

## What the System Offers

- Managing medicine information and inventory records.
- Adding, editing, deleting, and viewing medicine details.
- Tracking medicine batches, quantities, and expiration dates.
- Managing medicine reference numbers and names.
- Searching for medicines by reference number or name.
- Storing medicine details, including dosage, prices, uses, side effects, and precautions.
- Maintaining data locally using an SQLite database.

## Technologies Used

- Python
- Tkinter & ttk
- SQLite
- Pillow (PIL)

## Project Files

| File / Folder | Description                               |
| ------------- | ----------------------------------------- |
| `med.py`      | Main application and database operations. |
| `pharmacy.db` | Local SQLite database.                    |
| `image/`      | Images and application interface assets.  |
| `README.md`   | Project documentation.                    |

## Application Details

The application uses Tkinter to provide a desktop graphical interface, while SQLite handles local data storage and management. Pillow is used for image handling within the application.

The database is initialized automatically when the application starts for the first time.

## Running the Project

**1. Clone the repository**

```bash
git clone <repository-url>
```

**2. Navigate to the project directory**

```bash
cd Pharmacy_management-system-master
```

**3. Install the required library**

```bash
pip install Pillow
```

**4. Run the application**

```bash
python med.py
```

## Developer

**Ebrahem El-Sayed shaban**

Developed as a Python desktop application project.

---

_EBRAHEM PHARMACY – Organizing pharmacy operations through software._
