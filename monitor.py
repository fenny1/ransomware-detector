# Import the Observer class, which watches the file system for changes
from watchdog.observers import Observer

# Import the base event handler class that lets us react to file events
from watchdog.events import FileSystemEventHandler

# Import time so we can pause the program and keep it running
import time

from detector import RansomwareDetector

from logger import log_alert

detector = RansomwareDetector()



# Create a custom event handler by inheriting from FileSystemEventHandler
class FileMonitor(FileSystemEventHandler):

    # This method is automatically called when a file or directory is modified
    def on_modified(self, event):

        # Ignore directory changes and only respond to file modifications
        if not event.is_directory:
            # Alerts system that a change has occured
            if detector.record_event(event.src_path):
              log_alert("potential ransomware activity detected")
              print("ALERT: Suspicious behaviour detected")


# This block only runs if the file is executed directly (not imported)
if __name__ == "__main__":

    # Path to the folder we want to monitor (must already exist)
    path = "test_files"

    # Create an instance of our custom file event handler
    event_handler = FileMonitor()

    # Create the observer that will watch the file system
    observer = Observer()

    # Tell the observer:
    # - which handler to use
    # - which folder to watch
    # - and to include all subfolders
    observer.schedule(event_handler, path, recursive=True)

    # Start the observer in a background thread
    observer.start()

    try:
        # Keep the program running indefinitely
        while True:
            time.sleep(1)  # Sleep to reduce CPU usage

    # This runs when the user presses Ctrl + C in the terminal
    except KeyboardInterrupt:

        # Stop the observer from watching for changes
        observer.stop()

        # Wait for the observer thread to fully shut down
        observer.join()
