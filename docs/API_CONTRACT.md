# API Contract Document
## Employee Performance Analytics Service

---

## Overview

The Employee Performance Analytics API is a REST-based machine learning service that predicts employee performance scores and ratings based on employee attributes.

**Service Type**: Microservice
**Architecture**: REST API
**Language**: Python (Flask)
**Machine Learning Model**: Random Forest Regressor

---

## Service Details

### Base URL
```
http://localhost:5000
```

### Protocol
```
HTTP/HTTPS with JSON payloads
```

### Authentication
```
None (currently open access)
```

---

## Endpoints

### 1. Health Check
**Purpose**: Verify API is running and healthy

**Request**:
```
GET /health
```

**Response (200 OK)**:
```json
{
  "status": "OK",
  "message": "API is running"
}
```

**Use Case**: Call this before making predictions to ensure service is available

---

### 2. Batch Prediction (Main Endpoint)
**Purpose**: Analyze performance for multiple employees in one request

**Request**:
```
POST /predict-batch
Content-Type: application/json
```

**Request Body**:
```json
{
  "employees": [
    {
      "Name": "John Smith",
      "Department": "IT",
      "Gender": "M",
      "Age": 35,
      "Job_Title": "Senior Developer",
      "Years_At_Company": 5,
      "Monthly_Salary": 75000,
      "Work_Hours_Per_Week": 45,
      "Projects_Handled": 8,
      "Overtime_Hours": 20,
      "Sick_Days": 2,
      "Remote_Work_Frequency": 3,
      "Team_Size": 12,
      "Training_Hours": 40,
      "Promotions": 1,
      "Employee_Satisfaction_Score": 4.5,
      "Resigned": 0,
      "Education_Level": "Bachelor"
    }
  ]
}
```

**Response (200 OK)**:
```json
{
  "predictions": [
    {
      "performance_score": 4.6,
      "rating": "Excellent"
    }
  ]
}
```

**Response (400 Bad Request)**:
```json
{
  "error": "Missing required fields: Department, Gender, ..."
}
```

**Response (500 Internal Server Error)**:
```json
{
  "error": "Model prediction failed: [error details]"
}
```

---

## Request Field Specifications

### Employee Object Structure

| Field Name | Data Type | Required | Valid Values | Example |
|-----------|-----------|----------|--------------|---------|
| Name | String | Yes | Any string | "John Smith" |
| Department | String | Yes | "IT", "HR", "Finance", "Sales", "Marketing", "Operations" | "IT" |
| Gender | String | Yes | "M", "F" | "M" |
| Age | Integer | Yes | 18-80 | 35 |
| Job_Title | String | Yes | Any job title | "Senior Developer" |
| Years_At_Company | Integer | Yes | 0-50 | 5 |
| Monthly_Salary | Decimal | Yes | Any positive number | 75000 |
| Work_Hours_Per_Week | Integer | Yes | 0-60 | 45 |
| Projects_Handled | Integer | Yes | 0-100 | 8 |
| Overtime_Hours | Integer | Yes | 0-200 | 20 |
| Sick_Days | Integer | Yes | 0-365 | 2 |
| Remote_Work_Frequency | Integer | Yes | 0-5 (days per week) | 3 |
| Team_Size | Integer | Yes | 1-1000 | 12 |
| Training_Hours | Integer | Yes | 0-500 | 40 |
| Promotions | Integer | Yes | 0-50 | 1 |
| Employee_Satisfaction_Score | Decimal | Yes | 0.0-5.0 | 4.5 |
| Resigned | Integer | Yes | 0 (active) or 1 (resigned) | 0 |
| Education_Level | String | Yes | "High School", "Bachelor", "Master", "PhD" | "Bachelor" |

---

## Response Field Specifications

### Prediction Object Structure

| Field Name | Data Type | Description | Range |
|-----------|-----------|-------------|-------|
| performance_score | Float | Predicted performance rating | 0.0 - 5.0 |
| rating | String | Performance category | "Excellent", "Very Good", "Good", "Satisfactory", "Needs Improvement" |

### Performance Rating Scale

| Score Range | Rating | Description |
|------------|--------|-------------|
| 4.5 - 5.0 | Excellent | Top performer, exceeds expectations |
| 4.0 - 4.49 | Very Good | Strong performer, meets expectations |
| 3.5 - 3.99 | Good | Satisfactory performer, meets most expectations |
| 3.0 - 3.49 | Satisfactory | Acceptable performance, meets basic expectations |
| 0.0 - 2.99 | Needs Improvement | Below expectations, requires improvement |

---

## Error Codes & Messages

### HTTP Status Codes

| Code | Meaning | When It Occurs |
|------|---------|----------------|
| 200 | Success | Prediction completed successfully |
| 400 | Bad Request | Missing or invalid fields in request |
| 500 | Internal Server Error | Model prediction failed or server error |
| 503 | Service Unavailable | API server is down |

### Error Response Format

```json
{
  "error": "Human-readable error message"
}
```

### Common Error Messages

| Error Message | Cause | Solution |
|---------------|-------|----------|
| "Missing required fields: ..." | One or more required fields missing | Add all required fields to request |
| "Invalid field type for ..." | Field has wrong data type | Convert field to correct type (int, string, etc.) |
| "Invalid value for Gender: ..." | Gender not "M" or "F" | Use only "M" or "F" |
| "Model prediction failed: ..." | ML model error | Check all fields are valid, retry |
| "API server not responding" | Network issue | Ensure server is running on port 5000 |

---

## Request/Response Examples

### Example 1: Single Employee
**Request**:
```json
{
  "employees": [
    {
      "Name": "Alice Johnson",
      "Department": "IT",
      "Gender": "F",
      "Age": 32,
      "Job_Title": "Software Engineer",
      "Years_At_Company": 3,
      "Monthly_Salary": 78000,
      "Work_Hours_Per_Week": 42,
      "Projects_Handled": 6,
      "Overtime_Hours": 15,
      "Sick_Days": 2,
      "Remote_Work_Frequency": 4,
      "Team_Size": 10,
      "Training_Hours": 45,
      "Promotions": 1,
      "Employee_Satisfaction_Score": 4.3,
      "Resigned": 0,
      "Education_Level": "Master"
    }
  ]
}
```

**Response**:
```json
{
  "predictions": [
    {
      "performance_score": 4.35,
      "rating": "Very Good"
    }
  ]
}
```

---

### Example 2: Multiple Employees (Batch Processing)
**Request**:
```json
{
  "employees": [
    {
      "Name": "Employee A",
      "Department": "IT",
      "Gender": "M",
      "Age": 28,
      "Job_Title": "Developer",
      "Years_At_Company": 2,
      "Monthly_Salary": 65000,
      "Work_Hours_Per_Week": 40,
      "Projects_Handled": 4,
      "Overtime_Hours": 5,
      "Sick_Days": 3,
      "Remote_Work_Frequency": 2,
      "Team_Size": 8,
      "Training_Hours": 30,
      "Promotions": 0,
      "Employee_Satisfaction_Score": 3.8,
      "Resigned": 0,
      "Education_Level": "Bachelor"
    },
    {
      "Name": "Employee B",
      "Department": "Sales",
      "Gender": "F",
      "Age": 35,
      "Job_Title": "Sales Manager",
      "Years_At_Company": 6,
      "Monthly_Salary": 72000,
      "Work_Hours_Per_Week": 50,
      "Projects_Handled": 10,
      "Overtime_Hours": 25,
      "Sick_Days": 1,
      "Remote_Work_Frequency": 0,
      "Team_Size": 15,
      "Training_Hours": 50,
      "Promotions": 2,
      "Employee_Satisfaction_Score": 4.4,
      "Resigned": 0,
      "Education_Level": "Bachelor"
    }
  ]
}
```

**Response**:
```json
{
  "predictions": [
    {
      "performance_score": 3.72,
      "rating": "Good"
    },
    {
      "performance_score": 4.51,
      "rating": "Excellent"
    }
  ]
}
```

---

## Performance & Limits

### Batch Processing
- **Maximum employees per request**: 1000
- **Average processing time**: 0.5 - 2 seconds per batch
- **Response size**: ~50 bytes per prediction

### Scalability
- Can handle 100+ requests/second
- Supports concurrent connections
- Suitable for real-time and batch processing

---

## Integration Guidelines

### Required Implementation Steps

1. **Map your employee database** to the 18 required fields
2. **Handle null/missing values** (use 0 for numbers, empty string for text)
3. **Validate input data** before sending to API
4. **Implement error handling** for network failures
5. **Use batch processing** to optimize performance (1-1000 employees per request)
6. **Cache results** to reduce API calls for repeated analyses
7. **Add retry logic** with exponential backoff for reliability
8. **Log API calls** for debugging and monitoring

### Recommended Architecture

```
Your ERP System
    ↓
Employee Data Mapper
    ↓ (transforms to required fields)
Performance Analytics Client
    ↓ (batch processor)
REST API Caller
    ↓ (HTTP POST)
Flask API Service
    ↓ (prediction)
ML Model
    ↓ (returns predictions)
Performance Analytics Client
    ↓ (response handler)
Your UI/Database
```

---

## Service Level Agreement (SLA)

- **Availability**: 99.5% uptime
- **Response Time**: < 2 seconds for batch of 100
- **Data Retention**: No data is stored by the API
- **Support**: Contact technical team for issues

---

## Security Considerations

### Current Implementation
- No authentication required
- Open access (local network)

### Production Recommendations
- Implement API key authentication
- Use HTTPS/TLS encryption
- Rate limiting to prevent abuse
- Input validation on all fields
- Log all API calls for audit trail

---

## Data Privacy

- **Data Processing**: Data is only held in memory for processing
- **No Storage**: Predictions are returned but data is not stored
- **No Sharing**: Data is never shared with third parties
- **Compliance**: Ensure your implementation complies with privacy regulations

---

## Version Information

| Component | Version |
|-----------|---------|
| API Version | 1.0 |
| Python | 3.8+ |
| Flask | 2.3.3 |
| scikit-learn | 1.3.0 |
| pandas | 2.0.3 |

---

## Contact & Support

For technical support:
1. Check this API contract document
2. Review error messages in response
3. Check server logs for details
4. Contact development team with error details and request body

