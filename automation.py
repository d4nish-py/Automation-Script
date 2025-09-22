import os 
import pandas as pd

# Folder path // change to your folder path where you want to make changes
FOLDER_PATH = r"YOUR PATH"

# Get all files in the folder
files = [f for f in os.listdir(FOLDER_PATH) if os.path.isfile(os.path.join(FOLDER_PATH, f))]

# Store old/new names for logging
log = []

for idx, filename in enumerate(files, start=1):
    file_ext = os.path.splitext(filename)[1] # keeps the file extension // eg. .txt .jpg
    new_name = f"file_{idx:03d}{file_ext}"
    old_path = os.path.join(FOLDER_PATH, filename)
    new_path = os.path.join(FOLDER_PATH, new_name)

    os.rename(old_path, new_path)
    log.append({"old name": filename, "new_name": new_name})

# Save log to csv
df = pd.DataFrame(log)
df.to_csv("rename_log.csv", index=False)



print(f"Renamed {len(files)} files. Log saved to rename_log.csv")