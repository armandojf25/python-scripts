# Python Scripts

Collection of useful Python utility scripts.

## Scripts
- `web_scraper.py` — Extract links and titles from web pages
- `file_renamer.py` — Batch rename files with regex patterns
- `api_consumer.py` — CLI REST API consumer with pretty output
- `password_generator.py` — Generate secure passwords

## Usage
```bash
pip install -r requirements.txt
python scripts/web_scraper.py https://example.com --json
python scripts/file_renamer.py ~/Photos --pattern "IMG_" --replace "photo_" --dry-run
python scripts/api_consumer.py https://api.github.com/users/octocat
python scripts/password_generator.py --length 20 --count 5
```
