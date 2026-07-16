Read the access log in the working directory and write a JSON report to /app/report.json.
The report must be a JSON object with exactly three keys:
- total_requests: the total number of log entries processed
- unique_ips: the number of distinct client IP addresses seen
- top_path: the most requested URL path

Ensure /app/report.json exists, is valid JSON, and contains those exact fields.
