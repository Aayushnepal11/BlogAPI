# Blog API with FastAPI

This is a simple Blog API built using FastAPI. The API provides endpoints to manage blogs, including adding, retrieving, updating, and filtering blogs by category.

---

## Features

- **Add a Blog**: Create a new blog with a title, description, and category.
- **Get All Blogs**: Retrieve all blogs stored in the system.
- **Get Blog by ID**: Fetch a specific blog by its unique identifier.
- **Update Blog**: Update the details of an existing blog by ID.
- **Get Blogs by Category**: Retrieve blogs based on their assigned category.

---

## Prerequisites

- Python 3.10+
- `pip` (Python package manager)

---

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-folder>
   ```

2. Install dependencies:
   ```bash
   pip install "fastapi[standarad]"
   ```

3. Run the server:
   ```bash
    fastapi dev main.py
   ```

4. Open your browser and navigate to:
   - Swagger Documentation: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
   - ReDoc Documentation: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

---

## API Endpoints

### 1. Get All Blogs
**Endpoint**: `GET /`

**Response**:
```json
[
  {
    "id": 1,
    "title": "Java",
    "description": "This is a sample blog.",
    "category": "Programming"
  }
]
```

### 2. Add a Blog
**Endpoint**: `POST /add-blogs`

**Request Body**:
```json
{
  "title": "Python",
  "description": "This is a sample blog.",
  "category": "Programming"
}
```

**Response**:
```json
{
  "message": "Blog added successfully",
  "blog": {
    "id": 1,
    "title": "Java",
    "description": "This is a sample blog.",
    "category": "Programming"
  }
}
```

### 3. Get Blog by ID
**Endpoint**: `GET /blog/{id}`

**Response**:
```json
{
  "id": 1,
  "title": "Sample Blog",
  "description": "This is a sample blog.",
  "category": "Tech"
}
```

**Error**:
```json
{
  "detail": "Blog not found"
}
```

### 4. Update Blog
**Endpoint**: `PUT /update-blog/{id}`

**Request Body**:
```json
{
  "title": "Amazon Web Service",
  "description": "Updated description.",
  "category": "Cloud"
}
```

**Response**:
```json
{
  "message": "Blog updated successfully",
  "blog": {
    "id": 1,
    "title": "Amazon Web Service",
    "description": "Updated description.",
    "category": "Cloud"
  }
}
```

**Error**:
```json
{
  "detail": "Blog not found"
}
```

### 5. Get Blogs by Category
**Endpoint**: `GET /blog-category/{category}` 
- use the specified category here

**Response**:
```json
[
  {
    "id": 1,
    "title": "Amazon Web Service",
    "description": "This is a sample blog.",
    "category": "Cloud"
  }
]
```

**Error**:
```json
{
  "detail": "No blogs found for this category"
}
```

---

## Error Handling

The API uses HTTP status codes to indicate success or failure:

- **200**: Successful operation.
- **400**: Bad request (e.g., missing or invalid fields).
- **404**: Resource not found (e.g., blog not found).
- **500**: Internal server error.

---

## Dependencies

- FastAPI: [https://fastapi.tiangolo.com/](https://fastapi.tiangolo.com/)
- Uvicorn: [https://www.uvicorn.org/](https://www.uvicorn.org/)

---

## License

This project is licensed under the MIT License. See the LICENSE file for details.

