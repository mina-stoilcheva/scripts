import os
import shutil

def extract_photos(base_folder):
    # Destination parent folders
    before_photos_folder = os.path.join(base_folder, "Before Photos")
    day_1_photos_folder = os.path.join(base_folder, "Day 1 Photos")
    property_photos_folder = os.path.join(base_folder, "Air Purifier Location")

    # Ensure destination folders exist
    os.makedirs(before_photos_folder, exist_ok=True)
    os.makedirs(day_1_photos_folder, exist_ok=True)
    os.makedirs(property_photos_folder, exist_ok=True)

    # Go through subfolders inside the base folder
    for root, dirs, files in os.walk(base_folder):
        # Skip the destination folders themselves (avoid recursion)
        if root.startswith(before_photos_folder) or root.startswith(property_photos_folder):
            continue

        folder_name = os.path.basename(root)

        for filename in files:
            file_path = os.path.join(root, filename)
            filename_lower = filename.lower()

            if "before" in filename_lower:
                # Place into Before Photos/{subfolder name}
                target_subfolder = os.path.join(before_photos_folder, folder_name)
                os.makedirs(target_subfolder, exist_ok=True)
                shutil.copy2(file_path, os.path.join(target_subfolder, filename))
                print(f"📂 Copied {filename} → {target_subfolder}")

            if "day" in filename_lower:
                # Place into Day 1 Photos/{subfolder name}
                target_subfolder = os.path.join(day_1_photos_folder, folder_name)
                os.makedirs(target_subfolder, exist_ok=True)
                shutil.copy2(file_path, os.path.join(target_subfolder, filename))
                print(f"📂 Copied {filename} → {target_subfolder}")

            elif "property" in filename_lower:
                # Place into Air Purifier Location directly
                shutil.copy2(file_path, os.path.join(property_photos_folder, filename))
                print(f"📂 Copied {filename} → {property_photos_folder}")

    print("\n✅ Done extracting photos!")

# -------------------------------------------------------
# 👉 CHANGE this path to the main folder containing your subfolders
# Example: r"C:\Users\YourName\Pictures\Projects"
# -------------------------------------------------------
extract_photos(r"C:\Users\borov\Downloads\downloaded_file (7)")
