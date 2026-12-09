# LoL SoloQ Tracker
Tracks professional League of Legends players' solo queue matches using the Riot Games API.

## Overview
A Python-based application designed to collect, track, and analyze match data from professional League of Legends players.
Currently, the project focuses on retrieving ranked solo queue match data, extracting player statistics, and storing results in JSON format.

## Tech Stack
* Python  
* Riot Games API  
* Jenkins
* pytest
* Git / GitHub  
* JSON  

## Features
* Retrieve recent ranked solo queue matches  
* Extract champion, KDA, and match results  
* Store match data in JSON with duplicate detection  
* Automatically run unit tests through Jenkins Pipeline on GitHub push


## CI Pipeline
The project uses Jenkins to automate testing whenever code is pushed to GitHub.

<img width="1908" height="818" alt="스크린샷 2026-12-09 230006" src="https://github.com/user-attachments/assets/a13a1977-1211-4c83-97ac-8645b35d0f66" />

**GitHub Push → GitHub Webhook → Jenkins Pipeline → Install Dependencies → Run Unit Tests**

Jenkins automatically executes the test suite and reports the build result as SUCCESS or FAILURE.

## Testing
* The project uses pytest for automated unit testing.
* Current test coverage includes:
  * Match retrieval: Tests match ID retrieval using a mocked Riot API response.
  * Data storage: Tests saving match data to a JSON file.
  * Duplicate prevention: Verifies that duplicate matches are not saved.
  * Tests can be executed locally using:
```bash
python -m pytest tests/ -v
```

The tests use mocked responses and temporary directories to avoid making real API requests or modifying actual project data.
## Future Development
* Track multiple professional players  
* Implement performance statistics and data analysis  
* Expand unit test coverage
* Add integration tests for Riot API
