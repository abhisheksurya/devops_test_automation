# Python Automation Testing Programs

A collection of daily automation testing programs in Python, designed to demonstrate various testing concepts and techniques.

## Structure

Each day's program is stored in its own directory:

```
python_automation/
├── day_001/    # Basic Selenium WebDriver Test
├── day_002/    # (Coming soon)
├── day_003/    # (Coming soon)
└── ...
```

## Setup

1. Install Python 3.8 or higher
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running Tests

Run all tests in a specific day's folder:
```bash
pytest day_001/ -v
```

Run with HTML report:
```bash
pytest day_001/ -v --html=report.html
```

## Programs Index

| Day | Date | Topic | Description |
|-----|------|-------|-------------|
| 001 | 2026-01-22 | Selenium Basics | Basic WebDriver operations: navigation, element interaction, assertions |

## Technologies Used

- **Selenium WebDriver**: Browser automation
- **pytest**: Test framework
- **requests/httpx**: API testing
- **Allure**: Test reporting

## Contributing

Feel free to suggest new automation testing topics or improvements!
