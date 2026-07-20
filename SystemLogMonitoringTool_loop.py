# Assignment E: System Log Monitoring Tool
# Problem Statement
# Build a Log Monitoring System for a production environment.
# Given a list of log messages:
# ["INFO", "DEBUG", "WARNING", "ERROR", "INFO", "CRITICAL", "WARNING"]
# Requirements:
# 1.	Loop through log messages.
# 2.	Skip all "INFO" logs.
# 3.	Print only:
# o	"WARNING"
# o	"ERROR"
# 4.	Stop processing immediately when "CRITICAL" is encountered.
# ________________________________________
# Expected Logic:
# •	Loop through list
# •	If "CRITICAL" → break
# •	If "INFO" → continue
# •	If "WARNING" or "ERROR" → print

log_messages = ["INFO", "DEBUG", "WARNING", "ERROR", "INFO", "CRITICAL", "WARNING"]
for log in log_messages:
    if log == "CRITICAL":
        break  
    if log == "INFO":
        continue  
    if log in ["WARNING", "ERROR"]:
        print(log)

