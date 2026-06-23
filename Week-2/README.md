# User Management REST API

## Project Overview
Production-quality REST API built with Node.js + Express.js using in-memory storage.

## Tech Stack
- Node.js
- Express.js
- CORS
- dotenv
- nodemon
- express-validator

## Installation
```bash
npm install
```

## Run the Server
### Development
```bash
npm run dev
```

### Production
```bash
npm start
```

## Environment Variables
Create a `.env` file in the project root:
```env
PORT=5000
```

## Base URL
`http://localhost:5000`

## API Endpoints
### GET /api/users
- **Description**: Return all users
- **Status**: 200

Sample response:
```json
[
  {
    "id": 1,
    "name": "John Doe",
    "email": "john@example.com"
  }
]
```

### GET /api/users/:id
- **Description**: Return a single user by `id`
- **Status**: 200

If not found:
- **Status**: 404
```json
{
  "success": false,
  "message": "User not found"
}
```

### POST /api/users
- **Description**: Create a new user
- **Status**: 201

Sample request:
```json
{
  "name": "Shiv",
  "email": "shiv@gmail.com"
}
```

Success response:
```json
{
  "success": true,
  "message": "User created",
  "data": {
    "id": 2,
    "name": "Shiv",
    "email": "shiv@gmail.com"
  }
}
```

Validation error:
- **Status**: 400
```json
{
  "success": false,
  "errors": [
    {
      "type": "field",
      "msg": "Name is required",
      "path": "name",
      "location": "body"
    }
  ]
}
```

### DELETE /api/users/:id
- **Description**: Remove a user by `id`
- **Status**: 204 (No Content)

## Validation Rules (POST /api/users)
- `name`: required, minimum 3 characters
- `email`: required, must be a valid email

## Postman Collection
Import the collection file:
- `User Management REST API.postman_collection.json`

