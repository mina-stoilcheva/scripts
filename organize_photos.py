import os
import shutil
from collections import defaultdict

def organize_photos_by_prefix(folder_path):
    summary = defaultdict(int)  # keeps track of counts per prefix

    # Make sure the folder exists
    if not os.path.isdir(folder_path):
        print(f"❌ The folder {folder_path} does not exist.")
        return

    # Go through files in the folder
    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)

        # Skip directories
        if os.path.isdir(file_path):
            continue

        # Process only files that contain "_"
        if "_" in filename:
            prefix = filename.split("_")[0]
            target_folder = os.path.join(folder_path, prefix)

            # Create target folder if it doesn’t exist
            os.makedirs(target_folder, exist_ok=True)

            # Move the file into the target folder
            shutil.move(file_path, os.path.join(target_folder, filename))

            # Update summary
            summary[prefix] += 1

    # Print summary report
    print("\n📊 Summary Report:")
    if summary:
        for prefix, count in summary.items():
            print(f" - {prefix}: {count} file(s) organized")
    else:
        print("No files were organized. (No '_' found in file names)")

# ----------------------------------------------------------
# 👉 CHANGE the folder path below to the one with your photos
# Example: r"C:\Users\YourName\Pictures\Unsorted"
# ----------------------------------------------------------
organize_photos_by_prefix(r"C:\Users\borov\Downloads\downloaded_file (8)")
