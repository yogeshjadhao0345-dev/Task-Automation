# Task Automation with Python Scripts

One menu-driven program with three small automations:

1. **Move .jpg files** from `source_images/` to `moved_images/`
2. **Extract email addresses** from `sample_emails.txt` into `extracted_emails.txt`
3. **Scrape a webpage title** (default: https://example.com) into `page_title.txt`

## Concepts Used
`os`, `shutil`, `re`, `requests`, `file handling`

## How to Run
```
pip install -r requirements.txt
python automation.py
```
Sample files are included so options 1 and 2 work immediately.
Edit the settings at the top of `automation.py` to use your own folders, files or URL.
