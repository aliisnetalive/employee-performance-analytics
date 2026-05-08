# .NET Implementation Quick Reference
## Copy-Paste Ready Code

---

## ⚡ Quick Start (5 Minutes)

### Step 1: Copy the Employee Class
```csharp
public class Employee
{
    public string Name { get; set; }
    public string Department { get; set; }
    public string Gender { get; set; }
    public int Age { get; set; }
    public string Job_Title { get; set; }
    public int Years_At_Company { get; set; }
    public decimal Monthly_Salary { get; set; }
    public int Work_Hours_Per_Week { get; set; }
    public int Projects_Handled { get; set; }
    public int Overtime_Hours { get; set; }
    public int Sick_Days { get; set; }
    public int Remote_Work_Frequency { get; set; }
    public int Team_Size { get; set; }
    public int Training_Hours { get; set; }
    public int Promotions { get; set; }
    public decimal Employee_Satisfaction_Score { get; set; }
    public int Resigned { get; set; }
    public string Education_Level { get; set; }
}
```

### Step 2: Copy the Response Classes
```csharp
public class PredictionResponse
{
    [JsonPropertyName("predictions")]
    public List<Prediction> Predictions { get; set; }
}

public class Prediction
{
    [JsonPropertyName("performance_score")]
    public double PerformanceScore { get; set; }

    [JsonPropertyName("rating")]
    public string Rating { get; set; }
}
```

### Step 3: Copy the API Client
```csharp
public class PerformanceAnalyticsClient
{
    private readonly HttpClient _httpClient;
    private readonly string _apiUrl;

    public PerformanceAnalyticsClient(string apiUrl = "http://localhost:5000")
    {
        _httpClient = new HttpClient();
        _apiUrl = apiUrl;
    }

    public async Task<PredictionResponse> AnalyzeEmployeesAsync(List<Employee> employees)
    {
        try
        {
            var request = new { employees = employees };
            var json = JsonSerializer.Serialize(request);
            var content = new StringContent(json, Encoding.UTF8, "application/json");

            var response = await _httpClient.PostAsync($"{_apiUrl}/predict-batch", content);
            
            if (!response.IsSuccessStatusCode)
            {
                var errorContent = await response.Content.ReadAsStringAsync();
                throw new Exception($"API Error ({response.StatusCode}): {errorContent}");
            }

            var responseJson = await response.Content.ReadAsStringAsync();
            return JsonSerializer.Deserialize<PredictionResponse>(responseJson);
        }
        catch (HttpRequestException ex)
        {
            throw new Exception("Cannot connect to API. Ensure server is running on port 5000.", ex);
        }
    }

    public async Task<bool> IsHealthyAsync()
    {
        try
        {
            var response = await _httpClient.GetAsync($"{_apiUrl}/health");
            return response.IsSuccessStatusCode;
        }
        catch
        {
            return false;
        }
    }
}
```

### Step 4: Use It
```csharp
// Create client
var client = new PerformanceAnalyticsClient();

// Check API is running
if (!await client.IsHealthyAsync())
{
    Console.WriteLine("API is not running!");
    return;
}

// Prepare employees
var employees = new List<Employee>
{
    new Employee
    {
        Name = "John Smith",
        Department = "IT",
        Gender = "M",
        Age = 35,
        Job_Title = "Senior Developer",
        Years_At_Company = 5,
        Monthly_Salary = 75000,
        Work_Hours_Per_Week = 45,
        Projects_Handled = 8,
        Overtime_Hours = 20,
        Sick_Days = 2,
        Remote_Work_Frequency = 3,
        Team_Size = 12,
        Training_Hours = 40,
        Promotions = 1,
        Employee_Satisfaction_Score = 4.5m,
        Resigned = 0,
        Education_Level = "Bachelor"
    }
};

// Get predictions
var result = await client.AnalyzeEmployeesAsync(employees);

// Use results
foreach (var (emp, pred) in employees.Zip(result.Predictions))
{
    Console.WriteLine($"{emp.Name}: {pred.PerformanceScore}/5.0 ({pred.Rating})");
}
```

---

## 🔧 Common Tasks

### Task 1: Handle Null Values
```csharp
public static Employee SanitizeEmployee(Employee emp)
{
    emp.Name ??= "Unknown";
    emp.Department ??= "Unknown";
    emp.Gender ??= "M";
    emp.Job_Title ??= "Unknown";
    emp.Education_Level ??= "Unknown";
    
    return emp;
}

// Use it:
var cleanEmployee = SanitizeEmployee(employee);
```

### Task 2: Batch Processing
```csharp
public async Task AnalyzeAllEmployeesAsync(List<Employee> allEmployees)
{
    const int batchSize = 100;
    
    for (int i = 0; i < allEmployees.Count; i += batchSize)
    {
        var batch = allEmployees.Skip(i).Take(batchSize).ToList();
        var result = await client.AnalyzeEmployeesAsync(batch);
        
        // Process results
        foreach (var prediction in result.Predictions)
        {
            Console.WriteLine($"Score: {prediction.PerformanceScore}, Rating: {prediction.Rating}");
        }
    }
}
```

### Task 3: Retry Logic
```csharp
public async Task<PredictionResponse> AnalyzeWithRetryAsync(List<Employee> employees, int maxRetries = 3)
{
    for (int attempt = 1; attempt <= maxRetries; attempt++)
    {
        try
        {
            return await client.AnalyzeEmployeesAsync(employees);
        }
        catch (Exception ex) when (attempt < maxRetries)
        {
            var delay = Math.Pow(2, attempt - 1) * 1000; // Exponential backoff
            Console.WriteLine($"Attempt {attempt} failed. Retrying in {delay}ms...");
            await Task.Delay((int)delay);
        }
    }
    
    throw new Exception("Failed after all retries");
}
```

### Task 4: Caching Results
```csharp
public class CachedPerformanceClient
{
    private readonly PerformanceAnalyticsClient _client;
    private readonly Dictionary<string, Prediction> _cache = new();

    public CachedPerformanceClient(PerformanceAnalyticsClient client)
    {
        _client = client;
    }

    public async Task<List<Prediction>> AnalyzeWithCacheAsync(List<Employee> employees)
    {
        var uncached = employees.Where(e => !_cache.ContainsKey(e.Name)).ToList();
        
        if (uncached.Count > 0)
        {
            var results = await _client.AnalyzeEmployeesAsync(uncached);
            for (int i = 0; i < uncached.Count; i++)
            {
                _cache[uncached[i].Name] = results.Predictions[i];
            }
        }

        return employees.Select(e => _cache[e.Name]).ToList();
    }

    public void ClearCache() => _cache.Clear();
}
```

### Task 5: Logging
```csharp
public class LoggingPerformanceClient
{
    private readonly PerformanceAnalyticsClient _client;
    private readonly ILogger<LoggingPerformanceClient> _logger;

    public LoggingPerformanceClient(PerformanceAnalyticsClient client, ILogger<LoggingPerformanceClient> logger)
    {
        _client = client;
        _logger = logger;
    }

    public async Task<PredictionResponse> AnalyzeWithLoggingAsync(List<Employee> employees)
    {
        _logger.LogInformation($"Analyzing {employees.Count} employees...");
        
        try
        {
            var stopwatch = Stopwatch.StartNew();
            var result = await _client.AnalyzeEmployeesAsync(employees);
            stopwatch.Stop();

            _logger.LogInformation($"Analysis completed in {stopwatch.ElapsedMilliseconds}ms");
            return result;
        }
        catch (Exception ex)
        {
            _logger.LogError($"Analysis failed: {ex.Message}");
            throw;
        }
    }
}
```

---

## 📊 Expected Results Examples

### High Performer
```
Name: Sarah Williams
Score: 4.6/5.0
Rating: Excellent
```

### Good Performer
```
Name: John Smith
Score: 3.8/5.0
Rating: Good
```

### Needs Improvement
```
Name: New Employee
Score: 2.5/5.0
Rating: Needs Improvement
```

---

## ❌ Error Scenarios to Test

### Scenario 1: API Not Running
```csharp
// Should throw: "Cannot connect to API. Ensure server is running on port 5000."
try
{
    var client = new PerformanceAnalyticsClient("http://localhost:9999");
    await client.AnalyzeEmployeesAsync(employees);
}
catch (Exception ex)
{
    Console.WriteLine(ex.Message); // Connection error
}
```

### Scenario 2: Missing Required Field
```csharp
var invalidEmployee = new Employee { Name = "Test" }; // Missing most fields
// API returns 400: "Missing required fields: Department, Gender, ..."
```

### Scenario 3: Invalid Gender
```csharp
var invalidEmployee = new Employee
{
    // ...
    Gender = "X" // Should be "M" or "F"
};
// API may process or return error
```

---

## 🎯 Success Criteria

Your integration is working correctly when:

✅ API health check returns True
✅ Single employee returns score between 0-5
✅ Rating is one of: Excellent, Very Good, Good, Satisfactory, Needs Improvement
✅ Batch processing handles 100+ employees
✅ Error handling catches network failures gracefully
✅ Performance is < 2 seconds for 100 employees
✅ Results are consistent for same input data

---

## 📝 Integration Checklist

- [ ] Copy all classes to your project
- [ ] Update API URL for your environment
- [ ] Test with single employee first
- [ ] Test with SAMPLE_DATA/sample_employees.csv
- [ ] Implement error handling
- [ ] Add retry logic
- [ ] Test batch processing (100, 500, 1000 employees)
- [ ] Implement caching
- [ ] Add logging
- [ ] Performance test
- [ ] Ready for production

---

## 🚀 Minimal Working Example (Copy & Run)

```csharp
using System;
using System.Collections.Generic;
using System.Net.Http;
using System.Text.Json.Serialization;
using System.Threading.Tasks;

class Program
{
    static async Task Main()
    {
        var client = new PerformanceAnalyticsClient();

        var employees = new List<Employee>
        {
            new Employee
            {
                Name = "John", Department = "IT", Gender = "M", Age = 35,
                Job_Title = "Dev", Years_At_Company = 5, Monthly_Salary = 75000,
                Work_Hours_Per_Week = 45, Projects_Handled = 8, Overtime_Hours = 20,
                Sick_Days = 2, Remote_Work_Frequency = 3, Team_Size = 12,
                Training_Hours = 40, Promotions = 1,
                Employee_Satisfaction_Score = 4.5m, Resigned = 0,
                Education_Level = "Bachelor"
            }
        };

        var result = await client.AnalyzeEmployeesAsync(employees);
        Console.WriteLine($"Score: {result.Predictions[0].PerformanceScore}, Rating: {result.Predictions[0].Rating}");
    }
}
```

---

**More details in .NET_INTEGRATION_GUIDE.md**

