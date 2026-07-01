# Access Log Analysis Task

Analyze the Apache-style access log at `/app/access.log` and generate a JSON summary report.

## Success Criteria

1. Create a file at `/app/report.json` containing valid JSON
2. The JSON must include these exact keys:
   - `total_requests`: integer count of all log lines
   - `unique_ips`: integer count of distinct IP addresses
   - `top_path`: string of the most frequently requested URL path
3. The values must be correct based on the actual log data in `/app/access.log`

## Example Output Format

```json
{
  "total_requests": 6,
  "unique_ips": 3,
  "top_path": "/index.html"
}
```
