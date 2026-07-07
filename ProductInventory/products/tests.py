from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from .models import Product

class ProductAPITests(APITestCase):
    def setUp(self):
        self.product1 = Product.objects.create(
            product_name="Wireless Mouse",
            category="Electronics",
            brand="Logitech",
            price=899.0,
            quantity=50,
            supplier="ABC Distributors"
        )
        self.product2 = Product.objects.create(
            product_name="Mechanical Keyboard",
            category="Electronics",
            brand="Redragon",
            price=2499.0,
            quantity=20,
            supplier="XYZ Suppliers"
        )

    def test_add_product(self):
        url = reverse('add_product')
        data = {
            "product_name": "USB-C Charger",
            "category": "Accessories",
            "brand": "Samsung",
            "price": 1499.0,
            "quantity": 35,
            "supplier": "Tech World"
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['message'], "Product Added Successfully")
        self.assertEqual(response.data['product']['product_name'], "USB-C Charger")
        self.assertEqual(response.data['product']['price'], 1499.0)

    def test_get_products(self):
        url = reverse('get_products')
        response = self.client.get(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)
        self.assertEqual(response.data[0]['product_name'], "Wireless Mouse")
        self.assertEqual(response.data[1]['product_name'], "Mechanical Keyboard")

    def test_update_product(self):
        url = reverse('update_product', kwargs={'id': self.product1.id})
        data = {
            "product_name": "Wireless Mouse",
            "category": "Electronics",
            "brand": "Logitech",
            "price": 999.0,
            "quantity": 45,
            "supplier": "ABC Distributors"
        }
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['message'], "Product Updated Successfully")
        self.assertEqual(response.data['product']['price'], 999.0)
        self.assertEqual(response.data['product']['quantity'], 45)

    def test_delete_product(self):
        url = reverse('delete_product', kwargs={'id': self.product1.id})
        response = self.client.delete(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['message'], "Product Deleted Successfully")
        self.assertFalse(Product.objects.filter(pk=self.product1.id).exists())
