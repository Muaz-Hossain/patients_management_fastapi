# Patient Management API

A simple REST API built with **FastAPI** and **Pydantic** to manage patient records. It supports full CRUD operations, input validation, and automatically calculates BMI and a health verdict for each patient. Data is stored in a local JSON file.

## Features

- Create, view, update and delete patient records (full CRUD)
- Input validation with Pydantic (age, height, weight, gender)
- Computed fields: `bmi` and `verdict` (underweight / normal / overweight / obese)
- Partial updates: send only the fields you want to change
- Sort patients by height, weight or BMI
- Interactive API docs with Swagger UI at `/docs`

## Tech Stack

- Python
- FastAPI
- Pydantic
- Uvicorn
- JSON file storage

## Project Structure

```
.
├── main.py          # API code
├── patients.json    # data storage
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Muaz-Hossain/<your-repo-name>.git
cd <your-repo-name>
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux / macOS
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install fastapi uvicorn
```

### 4. Prepare the data file

Make sure `patients.json` is in the same folder as `main.py`. If it doesn't exist, create it with an empty object:

```json
{}
```

### 5. Run the server

```bash
uvicorn main:app --reload
```

Open the interactive docs in your browser: http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint                 | Description                          |
|--------|--------------------------|--------------------------------------|
| GET    | `/`                      | Check that the API is running        |
| GET    | `/view`                  | Get all patients                     |
| GET    | `/patient/{patient_id}`  | Get one patient by ID                |
| GET    | `/sort`                  | Sort patients by height, weight, bmi |
| POST   | `/create`                | Create a new patient                 |
| PUT    | `/edit/{patient_id}`     | Update an existing patient           |
| DELETE | `/delete/{patient_id}`   | Delete a patient                     |

### Sorting

```
GET /sort?sort_by=bmi&order=desc
```

- `sort_by`: `height`, `weight` or `bmi`
- `order`: `asc` (default) or `desc`

## Example

### Create a patient

`POST /create`

```json
{
  "id": "P001",
  "name": "Muaz",
  "city": "Dhaka",
  "age": 25,
  "gender": "male",
  "height": 1.70,
  "weight": 65
}
```

Response:

```json
{
  "message": "patient add successfully"
}
```

BMI and verdict are calculated automatically and saved with the record.

### Update a patient (partial)

`PUT /edit/P001`

```json
{
  "weight": 70
}
```

## Validation Rules

| Field    | Rule                          |
|----------|-------------------------------|
| `id`     | string, must be unique        |
| `age`    | integer, greater than 0       |
| `gender` | `male`, `female` or `other`   |
| `height` | float, in meters, > 0         |
| `weight` | float, in kg, > 0             |

## BMI Verdict

| BMI          | Verdict      |
|--------------|--------------|
| below 18.5   | underweight  |
| 18.5 to 24.9 | normal       |
| 25 to 29.9   | overweight   |
| 30 and above | obese        |

## Possible Improvements

- Replace JSON file storage with a database (SQLite or PostgreSQL)
- Add Docker support
- Use plural REST-style routes 
- Add automated tests

## Author

**Muaz Hossain**
GitHub: [Muaz-Hossain](https://github.com/Muaz-Hossain)
