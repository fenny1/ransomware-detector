import datetime # Used to generate timestamps for alert logs

def log_alert(message):
  # Append a timestamp alert message to the alerts log file
  
  # Opens the alert log file in append mode so previous alerts are preserved
  with open("alerts.log", "a") as f:
    
    # Get the current time in a standard, machine-readable format
    timestamp = datetime.datetime.now().isoformat()
    
    # Write the timestamp and alert message as a new line in the log file
    f.write(f"{timestamp} ALERT: {message}\n")