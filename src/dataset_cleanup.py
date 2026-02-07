from pathlib import Path


def _cleanup_split_dir(image_dir: Path, label_dir: Path):
    """
    Helper method to sync images and labels for a specific split (Train/Val/Test).
    """
    if not image_dir.exists():
        print(f"Skipping: {image_dir} does not exist.")
        return

    # Iterate through all files in the image directory
    for img_path in image_dir.iterdir():
        if img_path.is_file():
            # Construct the expected label path
            # Replaces suffix (e.g., .jpg) with .txt and changes parent dir
            label_path = label_dir / f"{img_path.stem}.txt"

            if not label_path.exists():
                try:
                    img_path.unlink()
                    print(
                        f"Removed: {img_path.name} (Missing label at {label_path.name})"
                    )
                except OSError as e:
                    print(f"Error deleting {img_path}: {e}")


def dataset_cleanup(root_dir_path: str):
    """
    Cleans up images that do not have corresponding label files.
    Expects a structure: root/images/[Train, Validation, Test] and root/labels/...
    """
    root = Path(root_dir_path)
    splits = ["Train", "Validation", "Test"]

    for split in splits:
        img_split_path = root / "images" / split
        lbl_split_path = root / "labels" / split

        print(f"--- Cleaning {split} set ---")
        _cleanup_split_dir(img_split_path, lbl_split_path)
