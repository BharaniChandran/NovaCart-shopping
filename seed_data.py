import os
import sys
# pyrefly: ignore [missing-import]
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from django.contrib.auth.models import User
from store.models import Category, Product

def seed():
    print("[INFO] Seeding NovaCart database...")

    # Create admin user if not exists
    if not User.objects.filter(username='admin').exists():
        admin = User.objects.create_superuser('admin', 'admin@novacart.com', 'admin123')
        print("  + Created Superuser: admin / admin123")

    # Categories
    categories_data = [
        {'name': 'Laptops & PCs', 'slug': 'laptops-pcs'},
        {'name': 'Audio & Headphones', 'slug': 'audio-headphones'},
        {'name': 'Wearables', 'slug': 'wearables'},
        {'name': 'Accessories & Gear', 'slug': 'accessories-gear'},
    ]

    categories = {}
    for cat in categories_data:
        obj, created = Category.objects.get_or_create(name=cat['name'], defaults={'slug': cat['slug']})
        categories[cat['name']] = obj
        if created:
            print(f"  + Created Category: {cat['name']}")

    # Products
    products_data = [
        {
            'name': 'NovaBook Pro 16" OLED Laptop',
            'category': categories['Laptops & PCs'],
            'price': 1499.99,
            'stock': 25,
            'is_featured': True,
            'image_url': 'https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=800&auto=format&fit=crop&q=80',
            'description': 'Engineered for creators and engineers. Features a 16-inch 4K OLED display, 32GB RAM, 1TB NVMe SSD, and ultra-fast NextGen processor.'
        },
        {
            'name': 'AeroStudio Wireless ANC Headphones',
            'category': categories['Audio & Headphones'],
            'price': 299.99,
            'stock': 40,
            'is_featured': True,
            'image_url': 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=800&auto=format&fit=crop&q=80',
            'description': 'Immersive spatial acoustics with active noise cancellation, custom 40mm titanium drivers, and 45-hour playback battery life.'
        },
        {
            'name': 'NovaWatch Ultra Smartwatch',
            'category': categories['Wearables'],
            'price': 349.50,
            'stock': 30,
            'is_featured': True,
            'image_url': 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=800&auto=format&fit=crop&q=80',
            'description': 'Titanium case with Sapphire crystal display. Advanced health sensors including heart rate, SpO2 monitoring, and dual-frequency GPS.'
        },
        {
            'name': 'CyberTouch RGB Mechanical Keyboard',
            'category': categories['Accessories & Gear'],
            'price': 129.99,
            'stock': 60,
            'is_featured': False,
            'image_url': 'https://images.unsplash.com/photo-1587829741301-dc798b83add3?w=800&auto=format&fit=crop&q=80',
            'description': 'Custom hot-swappable tactile switches, per-key RGB lighting, solid aluminum chassis, and low-latency wireless Bluetooth 5.2.'
        },
        {
            'name': 'PrecisionGrip Wireless Ergonomic Mouse',
            'category': categories['Accessories & Gear'],
            'price': 79.99,
            'stock': 50,
            'is_featured': False,
            'image_url': 'https://images.unsplash.com/photo-1527864550417-7fd91fc51a46?w=800&auto=format&fit=crop&q=80',
            'description': 'Designed for natural wrist posture with 26,000 DPI sensor, silent click switches, and multi-device connection switching.'
        },
        {
            'name': 'NovaSound Mini Bluetooth Speaker',
            'category': categories['Audio & Headphones'],
            'price': 69.95,
            'stock': 45,
            'is_featured': False,
            'image_url': 'https://images.unsplash.com/photo-1608043152269-423dbba4e7e1?w=800&auto=format&fit=crop&q=80',
            'description': 'Compact IP67 waterproof speaker packing 360-degree punchy bass, 15-hour playback, and rugged rubberized outdoor housing.'
        },
    ]

    for prod in products_data:
        p, created = Product.objects.get_or_create(
            name=prod['name'],
            defaults=prod
        )
        if created:
            print(f"  + Created Product: {prod['name']}")

    print("[SUCCESS] Database seeding completed successfully!")

if __name__ == '__main__':
    seed()
