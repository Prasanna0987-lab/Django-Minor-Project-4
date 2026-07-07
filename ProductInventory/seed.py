import os
import django

# Set the settings module
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ProductInventory.settings')
django.setup()

from products.models import Product

def seed():
    # Clear existing
    Product.objects.all().delete()
    
    # Add Product 1
    Product.objects.create(
        product_name="Wireless Mouse",
        category="Electronics",
        brand="Logitech",
        price=899.0,
        quantity=50,
        supplier="ABC Distributors"
    )
    
    # Add Product 2
    Product.objects.create(
        product_name="Mechanical Keyboard",
        category="Electronics",
        brand="Redragon",
        price=2499.0,
        quantity=20,
        supplier="XYZ Suppliers"
    )
    
    # Add Product 3
    Product.objects.create(
        product_name="USB-C Charger",
        category="Accessories",
        brand="Samsung",
        price=1499.0,
        quantity=35,
        supplier="Tech World"
    )
    
    # Add Product 4
    Product.objects.create(
        product_name="Gaming Headset",
        category="Electronics",
        brand="HyperX",
        price=3999.0,
        quantity=15,
        supplier="Gaming Store"
    )
    
    # Add Product 5
    Product.objects.create(
        product_name="External Hard Disk",
        category="Storage",
        brand="Seagate",
        price=5499.0,
        quantity=10,
        supplier="Digital Hub"
    )
    
    print(f"Seeding completed successfully! Created {Product.objects.count()} products.")

if __name__ == '__main__':
    seed()
