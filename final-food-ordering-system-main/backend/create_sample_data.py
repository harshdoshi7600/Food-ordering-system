#!/usr/bin/env python
import os
import sys
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'desidelight.settings')
django.setup()

from foodapp.models import Restaurant, Food, Review, User
from django.contrib.auth import get_user_model

def create_sample_data():
    User = get_user_model()
    
    # Create sample restaurants
    restaurants = [
        {
            'id': 1,
            'name': 'Spice Garden',
            'address': '123 Main Street, Downtown'
        },
        {
            'id': 2,
            'name': 'Tandoor House',
            'address': '456 Oak Avenue, Midtown'
        },
        {
            'id': 3,
            'name': 'Curry Corner',
            'address': '789 Pine Street, Uptown'
        }
    ]
    
    for restaurant_data in restaurants:
        restaurant, created = Restaurant.objects.get_or_create(
            id=restaurant_data['id'],
            defaults=restaurant_data
        )
        print(f"Restaurant {'created' if created else 'exists'}: {restaurant.name}")
    
    # Create sample food items
    foods = [
        {
            'id': 1,
            'name': 'Butter Chicken',
            'description': 'Creamy and rich chicken curry',
            'price': 15.99,
            'restaurant_id': 1,
            'category': 'Main Course',
            'availability': True,
            'ingredients': 'Chicken, butter, cream, tomatoes, spices'
        },
        {
            'id': 2,
            'name': 'Biryani',
            'description': 'Aromatic rice dish with spices',
            'price': 18.99,
            'restaurant_id': 1,
            'category': 'Main Course',
            'availability': True,
            'ingredients': 'Rice, chicken, spices, herbs'
        },
        {
            'id': 3,
            'name': 'Naan Bread',
            'description': 'Soft and fluffy bread',
            'price': 3.99,
            'restaurant_id': 2,
            'category': 'Bread',
            'availability': True,
            'ingredients': 'Flour, yeast, water, salt'
        },
        {
            'id': 4,
            'name': 'Tandoori Chicken',
            'description': 'Grilled chicken with spices',
            'price': 22.99,
            'restaurant_id': 2,
            'category': 'Main Course',
            'availability': True,
            'ingredients': 'Chicken, yogurt, spices, herbs'
        },
        {
            'id': 5,
            'name': 'Dal Makhani',
            'description': 'Creamy black lentils',
            'price': 12.99,
            'restaurant_id': 3,
            'category': 'Side Dish',
            'availability': True,
            'ingredients': 'Black lentils, cream, spices'
        },
        {
            'id': 6,
            'name': 'Paneer Tikka',
            'description': 'Grilled cottage cheese',
            'price': 14.99,
            'restaurant_id': 3,
            'category': 'Appetizer',
            'availability': True,
            'ingredients': 'Paneer, yogurt, spices'
        }
    ]
    
    for food_data in foods:
        food, created = Food.objects.get_or_create(
            id=food_data['id'],
            defaults=food_data
        )
        print(f"Food {'created' if created else 'exists'}: {food.name}")
    
    # Create sample reviews
    reviews = [
        {'food_id': 1, 'restaurant_id': 1, 'rating': 5, 'comment': 'Excellent taste!'},
        {'food_id': 1, 'restaurant_id': 1, 'rating': 4, 'comment': 'Very good'},
        {'food_id': 2, 'restaurant_id': 1, 'rating': 5, 'comment': 'Amazing biryani'},
        {'food_id': 3, 'restaurant_id': 2, 'rating': 4, 'comment': 'Fresh and soft'},
        {'food_id': 4, 'restaurant_id': 2, 'rating': 5, 'comment': 'Perfectly cooked'},
        {'food_id': 5, 'restaurant_id': 3, 'rating': 4, 'comment': 'Creamy and delicious'},
        {'food_id': 6, 'restaurant_id': 3, 'rating': 5, 'comment': 'Best paneer tikka!'}
    ]
    
    for review_data in reviews:
        review, created = Review.objects.get_or_create(
            food_id=review_data['food_id'],
            restaurant_id=review_data['restaurant_id'],
            rating=review_data['rating'],
            defaults={'comment': review_data['comment']}
        )
        print(f"Review {'created' if created else 'exists'}: {review.food.name} - {review.rating} stars")
    
    print("\nSample data creation completed!")

if __name__ == '__main__':
    create_sample_data() 