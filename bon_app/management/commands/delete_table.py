from django.core.management.base import BaseCommand
from bon_app.models import Product, Category, ProductImages


class Command(BaseCommand):
    help = 'Deletes all data from ProductImages, Product, and Category tables'

    def handle(self, *args, **kwargs):
        # 1. Check and delete ProductImages first (child model)
        product_images = ProductImages.objects.all()
        if product_images.exists():
            deleted_images_count = product_images.delete()[0]
            self.stdout.write(
                self.style.SUCCESS(f'Deleted {deleted_images_count} product images.')
            )
        else:
            self.stdout.write(self.style.WARNING('ProductImages table is already empty.'))

        # 2. Delete Product and Category next
        deleted_products_count = Product.objects.all().delete()[0]
        deleted_categories_count = Category.objects.all().delete()[0]

        self.stdout.write(
            self.style.SUCCESS(
                f'Deleted {deleted_products_count} products and {deleted_categories_count} categories.'
            )
        )
