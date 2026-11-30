import os
import string
from itertools import product
from django.core.management.base import BaseCommand

# Change this path to your exact main image folder path
MAIN_IMAGE_FOLDER = r"D:\project\Toy_store\project_images"

IMAGE_EXTENSIONS = {'.webp', '.jpg', '.jpeg', '.png', '.gif'}


def unique_char_generator():
    """Yields unique character tags: 'a', 'b', ..., 'z', 'aa', 'ab', ..."""
    chars = string.ascii_lowercase
    length = 1
    while True:
        for combo in product(chars, repeat=length):
            yield ''.join(combo)
        length += 1


class Command(BaseCommand):
    help = "Attaches a unique character tag to every image filename across all category folders."

    def handle(self, *args, **kwargs):
        if not os.path.exists(MAIN_IMAGE_FOLDER):
            self.stdout.write(self.style.ERROR(f"Folder not found: {MAIN_IMAGE_FOLDER}"))
            return

        tag_gen = unique_char_generator()
        renamed_count = 0

        for dirpath, dirnames, filenames in os.walk(MAIN_IMAGE_FOLDER):
            for filename in sorted(filenames):
                name, ext = os.path.splitext(filename)

                if ext.lower() not in IMAGE_EXTENSIONS:
                    continue

                unique_tag = next(tag_gen)
                new_filename = f"{name}_{unique_tag}{ext}"

                old_path = os.path.join(dirpath, filename)
                new_path = os.path.join(dirpath, new_filename)

                while os.path.exists(new_path):
                    unique_tag = next(tag_gen)
                    new_filename = f"{name}_{unique_tag}{ext}"
                    new_path = os.path.join(dirpath, new_filename)

                os.rename(old_path, new_path)
                renamed_count += 1
                self.stdout.write(f"Renamed: {filename} -> {new_filename}")

        self.stdout.write(
            self.style.SUCCESS(f"\nDone! Total images renamed: {renamed_count}")
        )
