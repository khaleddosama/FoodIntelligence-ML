
import zipfile
import random
import io
from pathlib import Path
from collections import defaultdict
from PIL import Image

# Paths
ZIP_PATH = Path(r"F:\Temp\fruits.zip")
DESTINATION = Path(
    r"F:\FoodIntelligence-ML\food_image_classification\data\processed\fruits_5_classes_70_15_15"
)

# Sampling configuration
SEED = 42
SAMPLE_COUNTS = {
    "Training": 560,
    "Validation": 120,
    "Test": 120,
}

FRUITS = ["Apple", "Avocado", "Banana", "Orange", "Pear"]
PREFIX = "fruits-360_original-size/fruits-360-original-size/"

random.seed(SEED)


def get_fruit(folder_name):
    """Identify the target fruit from its class-folder name."""
    for fruit in FRUITS:
        if folder_name.lower().startswith(fruit.lower()):
            return fruit
    return None


def main():
    with zipfile.ZipFile(ZIP_PATH, "r") as archive:
        for split, sample_count in SAMPLE_COUNTS.items():
            print(f"\nProcessing {split}...")

            # Group image paths by fruit variety
            groups = defaultdict(list)

            for name in archive.namelist():
                parts = name.split("/")

                if len(parts) != 5:
                    continue

                if parts[0] != "fruits-360_original-size":
                    continue
                if parts[1] != "fruits-360-original-size":
                    continue
                if parts[2] != split:
                    continue

                fruit = get_fruit(parts[3])

                if fruit and name.lower().endswith((".jpg", ".jpeg")):
                    groups[fruit, parts[3]].append(name)

            for fruit in FRUITS:
                varieties = {
                    variety: files
                    for (group_fruit, variety), files in groups.items()
                    if group_fruit == fruit
                }

                available = sum(len(files) for files in varieties.values())

                if available < sample_count:
                    raise ValueError(
                        f"Not enough {split} images for {fruit}: "
                        f"need {sample_count}, have {available}"
                    )

                # Shuffle each variety reproducibly
                for files in varieties.values():
                    files.sort()
                    random.shuffle(files)

                # Select proportionally across varieties
                selected = []
                remaining = sample_count
                active = list(varieties)

                while remaining > 0:
                    active = [v for v in active if varieties[v]]
                    if not active:
                        raise ValueError(f"Selection failed for {fruit}")

                    random.shuffle(active)
                    for variety in active:
                        if remaining == 0:
                            break
                        selected.append(varieties[variety].pop())
                        remaining -= 1

                # Extract selected images
                output_dir = DESTINATION / split / fruit
                output_dir.mkdir(parents=True, exist_ok=True)

                for index, image_path in enumerate(selected, start=1):
                    image_bytes = archive.read(image_path)

                    # Verify that the selected entry is a valid image
                    with Image.open(io.BytesIO(image_bytes)) as image:
                        image.verify()

                    output_path = output_dir / f"{fruit}_{index:04d}.jpg"
                    output_path.write_bytes(image_bytes)

                print(f"{fruit}: extracted {len(selected)} images")

    print("\nExtraction completed.")
    print("Expected total: 4,000 images")


if __name__ == "__main__":
    main()
