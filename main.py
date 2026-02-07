import os
import sys
from src.dataset_cleanup import dataset_cleanup
from src.path_cleanup import path_cleanup


def main():
    # Define the root directory path where 'images' and 'labels' are located
    root_data_path = "./../flip_the_bottle_v3_3"

    try:
        # Check if the path exists before running to avoid errors
        if os.path.exists(root_data_path):
            abs_path = os.path.abspath(root_data_path)
            print(f"Starting cleanup process for: {abs_path}")

            # Step 1: Sync Images and Labels (Remove images with missing labels)
            print("\n[Step 1/2] Syncing Images and Labels...")
            dataset_cleanup(root_data_path)

            # Step 2: Sync TXT Manifests (Remove stale paths from Train/Val/Test.txt)
            print("\n[Step 2/2] Cleaning Manifest TXT files...")
            path_cleanup(root_data_path)

            print("\n All cleanup processes completed successfully.")
        else:
            print(f"Error: The path '{root_data_path}' does not exist.")

    except PermissionError:
        print("Error: Permission denied. Please check your folder permissions.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        # Optional: use sys.exit(1) if you want to signal failure to a build pipeline
        sys.exit(1)


if __name__ == "__main__":
    main()
