# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Learn to build REST APIs using the FastAPI framework, including creating endpoints, handling HTTP requests and responses, and implementing basic CRUD operations.

## 📝 Tasks

### 🛠️ Set Up FastAPI Application

#### Description
Create a basic FastAPI application with a root endpoint that returns a welcome message.

#### Requirements
Completed program should:

- Import FastAPI and create an app instance
- Create a GET endpoint at "/" that returns a JSON response with a welcome message
- Run the server and verify the endpoint works

### 🛠️ Create Item Management Endpoints

#### Description
Implement CRUD operations for managing items using FastAPI endpoints.

#### Requirements
Completed program should:

- Create a GET endpoint at "/items" that returns a list of items
- Create a POST endpoint at "/items" that accepts JSON data to create a new item
- Create a GET endpoint at "/items/{item_id}" that returns a specific item by ID
- Use appropriate status codes and response models

### 🛠️ Add Query Parameters and Validation

#### Description
Enhance the API with query parameters and data validation using Pydantic models.

#### Requirements
Completed program should:

- Add query parameters to filter items (e.g., by category or price range)
- Use Pydantic models for request/response validation
- Handle error cases with appropriate HTTP status codes
- Include example requests and responses