# Database Integration System

A production-ready RESTful backend application demonstrating comprehensive database operations with Node.js, Express.js, and MongoDB. This project showcases database schema design, CRUD operations, relationships, validation, and secure query handling.

## Project Overview

This application provides a complete backend for managing users and tasks with the following features:

- User management (Create, Read, Update, Delete)
- Task management (Create, Read, Update, Delete)
- One-to-Many relationship between Users and Tasks
- Data validation and error handling
- Pagination and sorting
- Task filtering by completion status
- Mongoose ODM for database operations

## Folder Structure

```
project/
│
├── server.js                 # Main application entry point
├── package.json             # Project dependencies
├── .env.example             # Environment variables template
│
├── config/
│   └── database.js          # MongoDB connection configuration
│
├── models/
│   ├── User.js              # User schema and model
│   └── Task.js              # Task schema and model
│
├── controllers/
│   ├── userController.js    # User CRUD operations
│   └── taskController.js    # Task CRUD operations
│
├── routes/
│   ├── userRoutes.js        # User API endpoints
│   └── taskRoutes.js        # Task API endpoints
│
├── middleware/
│   └── errorHandler.js      # Global error handling middleware
│
├── README.md                # Project documentation
│
└── postman/
    └── collection.json      # Postman API collection
```

## Installation Steps

### Prerequisites

- Node.js (v14.0.0 or higher)
- npm or yarn
- MongoDB Atlas account

### Steps

1. Clone or download the project:
```bash
cd project
```

2. Install dependencies:
```bash
npm install
```

3. Create a `.env` file from `.env.example`:
```bash
cp .env.example .env
```

4. Update the `.env` file with your MongoDB URI and port:
```
NODE_ENV=development
PORT=5000
MONGODB_URL=mongodb+srv://username:password@cluster.mongodb.net/database-name?retryWrites=true&w=majority
```

## Environment Setup

### Local Development

The application uses environment variables managed through the `.env` file:

- `NODE_ENV`: Set to 'development' for local development
- `PORT`: Server port (default: 5000)
- `MONGODB_URL`: MongoDB connection string

### Running the Server

**Development Mode (with auto-reload):**
```bash
npm run dev
```

**Production Mode:**
```bash
npm start
```

The server will start and connect to MongoDB. You should see:
```
MongoDB connected successfully
Server running on port 5000
```

## MongoDB Atlas Setup

1. Go to [MongoDB Atlas](https://www.mongodb.com/cloud/atlas)
2. Create a new account or sign in
3. Create a new cluster
4. In the Cluster view, click "Connect"
5. Choose "Connect your application"
6. Select Node.js as driver and version
7. Copy the connection string
8. Replace username and password in the connection string
9. Paste the URI into your `.env` file as `MONGODB_URL`

## Database Schemas

### User Schema

```javascript
{
  name: String,              // Required, 2-50 characters
  email: String,             // Required, unique, valid email format
  age: Number,               // Required, minimum 18
  createdAt: Date,           // Auto-generated
  updatedAt: Date            // Auto-updated
}
```

### Task Schema

```javascript
{
  title: String,             // Required, 3-100 characters
  description: String,       // Optional, max 500 characters
  completed: Boolean,        // Default: false
  user: ObjectId,            // Required, references User
  createdAt: Date,           // Auto-generated
  updatedAt: Date            // Auto-updated
}
```

## Validation Rules

### User Validation

- **name**: Required, must be 2-50 characters
- **email**: Required, must be unique, must be valid email format
- **age**: Required, must be >= 18 and <= 150

### Task Validation

- **title**: Required, must be 3-100 characters
- **description**: Optional, max 500 characters
- **user**: Required, must be valid ObjectId, must reference existing user

## API Documentation

### Response Format

**Success Response:**
```json
{
  "success": true,
  "data": {
    // Response data
  }
}
```

**Error Response:**
```json
{
  "success": false,
  "message": "Error description"
}
```

### HTTP Status Codes

- `200`: OK - Request successful
- `201`: Created - Resource created successfully
- `400`: Bad Request - Validation error or invalid request
- `404`: Not Found - Resource not found
- `500`: Internal Server Error - Server error

## User Endpoints

### Create User

**Request:**
```http
POST /api/users
Content-Type: application/json

{
  "name": "John Doe",
  "email": "john@example.com",
  "age": 25
}
```

**Response (201):**
```json
{
  "success": true,
  "data": {
    "_id": "507f1f77bcf86cd799439011",
    "name": "John Doe",
    "email": "john@example.com",
    "age": 25,
    "createdAt": "2024-01-15T10:30:00.000Z",
    "updatedAt": "2024-01-15T10:30:00.000Z"
  }
}
```

### Get All Users

**Request:**
```http
GET /api/users?page=1&limit=10&sort=-createdAt
```

**Response (200):**
```json
{
  "success": true,
  "data": [
    {
      "_id": "507f1f77bcf86cd799439011",
      "name": "John Doe",
      "email": "john@example.com",
      "age": 25,
      "createdAt": "2024-01-15T10:30:00.000Z"
    }
  ],
  "pagination": {
    "total": 1,
    "page": 1,
    "pages": 1,
    "limit": 10
  }
}
```

### Get User by ID

**Request:**
```http
GET /api/users/507f1f77bcf86cd799439011
```

**Response (200):**
```json
{
  "success": true,
  "data": {
    "_id": "507f1f77bcf86cd799439011",
    "name": "John Doe",
    "email": "john@example.com",
    "age": 25,
    "createdAt": "2024-01-15T10:30:00.000Z"
  }
}
```

### Update User

**Request:**
```http
PUT /api/users/507f1f77bcf86cd799439011
Content-Type: application/json

{
  "name": "John Smith",
  "age": 26
}
```

**Response (200):**
```json
{
  "success": true,
  "data": {
    "_id": "507f1f77bcf86cd799439011",
    "name": "John Smith",
    "email": "john@example.com",
    "age": 26,
    "createdAt": "2024-01-15T10:30:00.000Z",
    "updatedAt": "2024-01-15T11:00:00.000Z"
  }
}
```

### Delete User

**Request:**
```http
DELETE /api/users/507f1f77bcf86cd799439011
```

**Response (200):**
```json
{
  "success": true,
  "message": "User deleted successfully",
  "data": {
    "_id": "507f1f77bcf86cd799439011",
    "name": "John Doe",
    "email": "john@example.com",
    "age": 25
  }
}
```

### Get User with Tasks

**Request:**
```http
GET /api/users/507f1f77bcf86cd799439011/tasks
```

**Response (200):**
```json
{
  "success": true,
  "data": {
    "user": {
      "_id": "507f1f77bcf86cd799439011",
      "name": "John Doe",
      "email": "john@example.com",
      "age": 25
    },
    "tasks": [
      {
        "_id": "507f1f77bcf86cd799439012",
        "title": "Complete project",
        "description": "Finish the database integration system",
        "completed": false,
        "user": "507f1f77bcf86cd799439011",
        "createdAt": "2024-01-15T10:35:00.000Z"
      }
    ]
  }
}
```

## Task Endpoints

### Create Task

**Request:**
```http
POST /api/tasks
Content-Type: application/json

{
  "title": "Complete project",
  "description": "Finish the database integration system",
  "completed": false,
  "user": "507f1f77bcf86cd799439011"
}
```

**Response (201):**
```json
{
  "success": true,
  "data": {
    "_id": "507f1f77bcf86cd799439012",
    "title": "Complete project",
    "description": "Finish the database integration system",
    "completed": false,
    "user": {
      "_id": "507f1f77bcf86cd799439011",
      "name": "John Doe",
      "email": "john@example.com",
      "age": 25
    },
    "createdAt": "2024-01-15T10:35:00.000Z"
  }
}
```

### Get All Tasks

**Request:**
```http
GET /api/tasks?completed=false&sort=-createdAt
```

**Response (200):**
```json
{
  "success": true,
  "data": [
    {
      "_id": "507f1f77bcf86cd799439012",
      "title": "Complete project",
      "description": "Finish the database integration system",
      "completed": false,
      "user": {
        "_id": "507f1f77bcf86cd799439011",
        "name": "John Doe",
        "email": "john@example.com",
        "age": 25
      },
      "createdAt": "2024-01-15T10:35:00.000Z"
    }
  ]
}
```

### Get Task by ID

**Request:**
```http
GET /api/tasks/507f1f77bcf86cd799439012
```

**Response (200):**
```json
{
  "success": true,
  "data": {
    "_id": "507f1f77bcf86cd799439012",
    "title": "Complete project",
    "description": "Finish the database integration system",
    "completed": false,
    "user": {
      "_id": "507f1f77bcf86cd799439011",
      "name": "John Doe",
      "email": "john@example.com",
      "age": 25
    },
    "createdAt": "2024-01-15T10:35:00.000Z"
  }
}
```

### Update Task

**Request:**
```http
PUT /api/tasks/507f1f77bcf86cd799439012
Content-Type: application/json

{
  "title": "Complete project documentation",
  "completed": true
}
```

**Response (200):**
```json
{
  "success": true,
  "data": {
    "_id": "507f1f77bcf86cd799439012",
    "title": "Complete project documentation",
    "description": "Finish the database integration system",
    "completed": true,
    "user": {
      "_id": "507f1f77bcf86cd799439011",
      "name": "John Doe",
      "email": "john@example.com",
      "age": 25
    },
    "createdAt": "2024-01-15T10:35:00.000Z",
    "updatedAt": "2024-01-15T11:05:00.000Z"
  }
}
```

### Delete Task

**Request:**
```http
DELETE /api/tasks/507f1f77bcf86cd799439012
```

**Response (200):**
```json
{
  "success": true,
  "message": "Task deleted successfully",
  "data": {
    "_id": "507f1f77bcf86cd799439012",
    "title": "Complete project",
    "description": "Finish the database integration system",
    "completed": false,
    "user": "507f1f77bcf86cd799439011"
  }
}
```

## Error Examples

### Validation Error

**Request:**
```http
POST /api/users
Content-Type: application/json

{
  "name": "John",
  "email": "invalid-email",
  "age": 15
}
```

**Response (400):**
```json
{
  "success": false,
  "message": "Please provide a valid email address, Age must be at least 18"
}
```

### Duplicate Email Error

**Request:**
```http
POST /api/users
Content-Type: application/json

{
  "name": "Jane Doe",
  "email": "john@example.com",
  "age": 25
}
```

**Response (400):**
```json
{
  "success": false,
  "message": "Email already exists"
}
```

### Resource Not Found

**Request:**
```http
GET /api/users/507f1f77bcf86cd799439999
```

**Response (404):**
```json
{
  "success": false,
  "message": "User not found"
}
```

### Invalid ID Format

**Request:**
```http
GET /api/users/invalid-id
```

**Response (400):**
```json
{
  "success": false,
  "message": "Invalid user ID format"
}
```

## Query Parameters

### Pagination

- `page`: Page number (default: 1)
- `limit`: Items per page (default: 10)

Example: `/api/users?page=2&limit=20`

### Sorting

- `sort`: Sort field with - prefix for descending (default: '-createdAt')

Examples:
- `/api/users?sort=name` (ascending)
- `/api/users?sort=-age` (descending)
- `/api/tasks?sort=-createdAt`

### Filtering (Tasks)

- `completed`: Filter by completion status (true/false)

Example: `/api/tasks?completed=true`

## Security Features

- Input validation using Mongoose schema validation
- Email uniqueness enforcement at database level
- Invalid ObjectId detection and rejection
- Type casting and sanitization
- Error messages without sensitive information
- Query parameter validation
- CORS enabled for cross-origin requests

## Technologies Used

- **Node.js**: JavaScript runtime
- **Express.js**: Web application framework
- **MongoDB**: NoSQL database
- **Mongoose**: ODM (Object Data Modeling) library
- **dotenv**: Environment variable management
- **cors**: Cross-Origin Resource Sharing middleware
- **nodemon**: Development tool for auto-reload

## Development

### Running Tests

To test the API endpoints:

1. Import the Postman collection (`postman/collection.json`) into Postman
2. Set the `base_url` variable to `http://localhost:5000`
3. Run the requests to test all endpoints

### Project Structure Best Practices

- **Separation of Concerns**: Controllers handle business logic, routes handle HTTP requests, models define data structure
- **Error Handling**: Centralized error handling middleware for consistent error responses
- **Validation**: Schema-level validation ensures data integrity
- **Population**: Mongoose `populate()` used for relationship resolution
- **Lean Queries**: Used when populated data not needed for performance
- **Environment Configuration**: All sensitive data in environment variables
- **Code Organization**: Logical file structure for scalability

## Performance Optimizations

- Lean queries for read-only operations
- Indexed unique email field
- Pagination to limit data transfer
- Skip and limit for database-level pagination
- Single database query for user with tasks

## Scalability Considerations

- Database connection pooling through Mongoose
- Stateless server design for horizontal scaling
- Middleware for consistent request/response handling
- Error handling doesn't leak implementation details
- CORS configured for external API consumers

## Troubleshooting

### MongoDB Connection Error

- Verify MONGODB_URL is correct in .env file
- Check MongoDB Atlas cluster is active
- Ensure IP address is whitelisted in MongoDB Atlas
- Verify username and password are URL encoded if they contain special characters

### Duplicate Email Error on Valid Email

- Clear database of previous entries
- Verify email is unique across the collection
- Check for hidden whitespace in email field

### Port Already in Use

- Change PORT in .env file
- Or kill process using the port: `lsof -i :5000` then `kill -9 <PID>`

### Validation Errors

- Ensure all required fields are provided
- Email must be valid format
- Age must be >= 18
- Task title must be 3+ characters
- Valid ObjectIds must be 24 character hex strings

## License

This project is open source and available under the ISC license.

## Support

For issues or questions, please refer to the project documentation or create an issue in the repository.
