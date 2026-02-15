# Provides time-related functions, such as sleep()
import time

# Provides functions for interacting with the operating system
import os


# Simulates file modification activity inside a folder
def simulate_activity():

    # Folder containing files we want to modify
    folder = "test_files"

    # Loop through every file name in the folder
    for filename in os.listdir(folder):

        # Build the full file path (folder + filename)
        path = os.path.join(folder, filename)

        # Open the file in append mode so existing content is preserved
        with open(path, "a") as f:
            # Write a marker line to simulate a file modification
            f.write("\nMODIFIED")

        # Pause briefly to simulate staggered file changes
        time.sleep(0.5)


# This ensures the function only runs when the script is executed directly
if __name__ == "__main__":
    simulate_activity()
