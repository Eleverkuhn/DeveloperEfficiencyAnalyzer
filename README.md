# Developer Efficiency Analyzer

## Libraries
---
- Standard python library
- pytest 
- [prettytable](https://github.com/prettytable/prettytable)
- coveragepy
## Examples
---
### Test Coverage
![Diagram](examples/coverage_percent.jpg)
### Report From Multiple Files
![Diagram](examples/multiple_files_output.jpg)
### Report From employees_1.csv
![Diagram](examples/employees1_output.jpg)
### Report From employees_2.csv
![Diagram](examples/employees2_output.jpg)
### Help Message
![Diagram](examples/help.jpg)
### Empty Input Error
![Diagram](examples/empty_input_error.jpg)
### Invalid Extension Error
![Diagram](examples/invalid_extension_error.jpg)
### Unexisting File Error
![Diagram](examples/unexisting_file_error.jpg)
### Unsupported Report Type Error
![Daigram](examples/unsupported_report_type_error.jpg)
---
## Requirements 
---
- Python 3.13.7
- pip
## Installation
---
Clone repository
```bash
git clone https://github.com/Eleverkuhn/DeveloperEfficiencyAnalyzer
```
Create and activate virtual environment
```bash
python -m venv venv
source venv/bin/activate
```
Install dependencies
```bash
pip install -r requirements.txt
```
Run tests
```
pytest .
```
## Usage
---
```
python3 main.py --files example.csv --report performance
```
---
