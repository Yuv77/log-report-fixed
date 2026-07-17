There is an Apache-style access log at /app/access.log. Each line is one request: the first whitespace-separated field is the client IP address, and the quoted request section contains the HTTP method and the request path.



Parse the log and write a summary report to /app/report.json. The report must be a single JSON object with exactly these three keys: "total\_requests" (integer), "unique\_ips" (integer), and "top\_path" (string).



Success criteria:



1\. /app/report.json exists and is a valid JSON object containing exactly the keys total\_requests, unique\_ips, and top\_path.

2\. total\_requests equals the number of non-empty lines in /app/access.log.

3\. unique\_ips equals the number of distinct client IP addresses appearing in the log.

4\. top\_path is the request path that appears most frequently in the log, written with a leading slash, e.g. "/index.html".

