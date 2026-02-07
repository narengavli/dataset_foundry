from pathlib import Path


def path_cleanup(root_dir_path: str):
    """
    Cleans up entries in manifest TXT files if the referenced image files
    do not exist on the local disk.
    """
    root = Path(root_dir_path)
    manifest_files = ["Train.txt", "Validation.txt", "Test.txt"]

    for manifest_name in manifest_files:
        manifest_path = root / manifest_name

        if not manifest_path.exists():
            print(f"Skipping: {manifest_name} not found in {root}")
            continue

        print(f"--- Syncing manifest: {manifest_name} ---")

        valid_lines = []
        deleted_count = 0

        # Read the existing paths
        with open(manifest_path, "r") as f:
            lines = f.read().splitlines()

        for line in lines:
            if not line.strip():
                continue

            # Logic: Remove 'data/' prefix from the string
            # Example: 'data/images/Train/abc.jpg' -> 'images/Train/abc.jpg'
            relative_path_str = (
                line.replace("data/", "", 1) if line.startswith("data/") else line
            )

            # Construct absolute path to check on disk
            actual_file_path = root / relative_path_str

            if actual_file_path.exists():
                valid_lines.append(line)
            else:
                deleted_count += 1
                print(f"Removing reference: {line}")

        # Overwrite the file with only the valid paths
        with open(manifest_path, "w") as f:
            for valid_line in valid_lines:
                f.write(valid_line + "\n")

        print(f"Cleaned {manifest_name}: {deleted_count} stale paths removed.")
