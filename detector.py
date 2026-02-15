import timestamps # Import time module to work with timestamps
from collection import defaultdict #imports defaultdict to automatically creatre lists for new keys


# Defines a class to simulate ransomare-like detection
class RansomewareDetector
  #Contructor initializes the detector with optional threshold and time_window
  def __init__ (self, threshold=5, time_windows=10):
    
    #Dictionary to track file modification events by type
    #defaultdict(list) automatically creates an empty list for a new keys
    self.events = defaultdict(list)
    
    #threshold is the number of modifications considered suspicious
    self.threshold = threshold
    
    # Time windows (in seconds) in which the modifications must occur
    self.time_windows = time_windows
    
    
  #Method to record a file modification event
  def record_event(self, filepath):
    
    #Gets the current timestamp in seconds
    now = time.time()
    
    #Append the current timestamp to the list of modified events
    self.events["modified"].append(now)
    
    
    #Remove old events that happened before the time windows
    #Keeps only events within the last 'time_windows' seconds
    self.events["modified"] = [
      t for t in self.events["modified"]
      if now - t <= self.time_windows
      
      ]
      
      # Cehcks if the number of recent events exceeds the threshold
      if len(self.events["modified"]) >= self.threshold:
        
        # Return True if suspicious activity detected
        return True
        
      
      # Otherwise, return False (no suspicious activity yet)
      return False