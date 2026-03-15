# Cyber Log Analysis

This small project analyzes a web activity log to find suspicious behavior.

The idea comes from a cybersecurity job simulation where I had to inspect a web_requests.log file and determine whether an attack could have happened. While looking through the logs, I noticed repeated API requests happening at very regular time intervals. That pattern usually suggests an automated script rather than a normal user.

## What this project does

The Python script reads the log file and looks for repeated requests to the machine status API.  
If the requests happen at a fixed interval, the script flags that activity as suspicious.

## Files in this project

detect_attack.py  
Python script that analyzes the log file.

web_activity.log  
Log file containing the web requests used in the analysis.

## How to run

```bash
python detect_attack.py
