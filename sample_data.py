# Sample data for the recommendation engine - INDIAN RUPEE VERSION 🇮🇳
import pandas as pd
from datetime import datetime, timedelta
import random

def generate_sample_products():
    """Generate 50 sample products with Indian prices and proper images"""
    products = [
        {
            'id': 1, 'name': "Wireless Noise-Cancelling Headphones", 'category': "Electronics",
            'price': 24999, 'tags': "audio, wireless, bluetooth, noise-cancelling, music, premium",
            'description': "Premium sound quality with active noise cancellation technology",
            'rating': 4.8, 'review_count': 1247, 'stock': 45,
            'seasonal_weight': 1.2, 'featured': True, 'image': "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=400&h=300&fit=crop"
        },
        {
            'id': 2, 'name': "MacBook Pro 16-inch", 'category': "Electronics",
            'price': 199999, 'tags': "laptop, apple, macbook, pro, computing, premium, work",
            'description': "Powerful laptop for professionals and creatives with M2 chip",
            'rating': 4.9, 'review_count': 892, 'stock': 23,
            'seasonal_weight': 1.0, 'featured': True, 'image': "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=400&h=300&fit=crop"
        },
        {
            'id': 3, 'name': "Smart Fitness Watch Series X", 'category': "Fitness",
            'price': 28999, 'tags': "fitness, watch, health, tracking, smartwatch, wearable",
            'description': "Advanced health monitoring and fitness tracking with GPS",
            'rating': 4.6, 'review_count': 1567, 'stock': 78,
            'seasonal_weight': 1.3, 'featured': True, 'image': "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=400&h=300&fit=crop"
        },
        {
            'id': 4, 'name': "Mechanical Gaming Keyboard RGB", 'category': "Electronics",
            'price': 10799, 'tags': "keyboard, mechanical, gaming, rgb, typing, responsive",
            'description': "Responsive mechanical keys with customizable RGB lighting",
            'rating': 4.7, 'review_count': 2341, 'stock': 156,
            'seasonal_weight': 1.1, 'featured': False, 'image': "https://images.unsplash.com/photo-1541140532154-b024d705b90a?w=400&h=300&fit=crop"
        },
        {
            'id': 5, 'name': "Portable Bluetooth Speaker", 'category': "Electronics",
            'price': 7499, 'tags': "speaker, portable, bluetooth, audio, music, outdoor",
            'description': "Crystal clear sound in a compact waterproof design",
            'rating': 4.4, 'review_count': 892, 'stock': 234,
            'seasonal_weight': 1.0, 'featured': False, 'image': "https://images.unsplash.com/photo-1608043152269-423dbba4e7e1?w=400&h=300&fit=crop"
        },
        {
            'id': 6, 'name': "Premium Yoga Mat", 'category': "Fitness",
            'price': 4999, 'tags': "yoga, fitness, mat, exercise, wellness, non-slip",
            'description': "Non-slip mat for comfortable yoga practice",
            'rating': 4.7, 'review_count': 567, 'stock': 189,
            'seasonal_weight': 1.4, 'featured': False, 'image': "https://images.unsplash.com/photo-1599901860904-17e6ed7083a0?w=400&h=300&fit=crop"
        },
        {
            'id': 7, 'name': "4K Ultra HD Smart TV", 'category': "Electronics",
            'price': 74999, 'tags': "tv, 4k, smart, entertainment, television, streaming",
            'description': "Immersive viewing experience with smart features",
            'rating': 4.5, 'review_count': 1789, 'stock': 67,
            'seasonal_weight': 1.2, 'featured': True, 'image': "https://images.unsplash.com/photo-1593359677879-a4bb92f829d1?w=400&h=300&fit=crop"
        },
        {
            'id': 8, 'name': "Wireless Gaming Mouse", 'category': "Electronics",
            'price': 6649, 'tags': "mouse, gaming, wireless, precision, ergonomic, responsive",
            'description': "High-precision wireless gaming mouse with RGB",
            'rating': 4.6, 'review_count': 1234, 'stock': 278,
            'seasonal_weight': 1.0, 'featured': False, 'image': "https://images.unsplash.com/photo-1527864550417-7fd91fc51a46?w=400&h=300&fit=crop"
        },
        {
            'id': 9, 'name': "Smart Home Hub", 'category': "Smart Home",
            'price': 10799, 'tags': "smart, home, hub, automation, voice, alexa, google",
            'description': "Central control for your smart home devices",
            'rating': 4.3, 'review_count': 456, 'stock': 145,
            'seasonal_weight': 1.1, 'featured': False, 'image': "https://images.unsplash.com/photo-1558618666-fcd25856cd63?w=400&h=300&fit=crop"
        },
        {
            'id': 10, 'name': "Noise Cancelling Earbuds", 'category': "Electronics",
            'price': 16599, 'tags': "earbuds, wireless, noise-cancelling, audio, portable, compact",
            'description': "True wireless earbuds with active noise cancellation",
            'rating': 4.5, 'review_count': 987, 'stock': 89,
            'seasonal_weight': 1.3, 'featured': True, 'image': "https://images.unsplash.com/photo-1590658165737-15a047b8b5e0?w=400&h=300&fit=crop"
        },
        {
            'id': 11, 'name': "Gaming Monitor 27-inch", 'category': "Electronics",
            'price': 37349, 'tags': "monitor, gaming, display, high-refresh, 144hz",
            'description': "High refresh rate gaming monitor for smooth gameplay",
            'rating': 4.7, 'review_count': 1345, 'stock': 56,
            'seasonal_weight': 1.0, 'featured': False, 'image': "https://images.unsplash.com/photo-1632852207896-4277a7b505a3?w=400&h=300&fit=crop"
        },
        {
            'id': 12, 'name': "Smart Water Bottle", 'category': "Fitness",
            'price': 3319, 'tags': "water, bottle, smart, hydration, fitness, tracking",
            'description': "Track your hydration throughout the day with smart reminders",
            'rating': 4.2, 'review_count': 678, 'stock': 234,
            'seasonal_weight': 1.1, 'featured': False, 'image': "https://images.unsplash.com/photo-1602143407151-7111542de6e8?w=400&h=300&fit=crop"
        },
        {
            'id': 13, 'name': "Wireless Charging Pad", 'category': "Electronics",
            'price': 2499, 'tags': "charger, wireless, charging, pad, qi, fast-charging",
            'description': "Fast wireless charging for compatible devices",
            'rating': 4.1, 'review_count': 892, 'stock': 345,
            'seasonal_weight': 1.0, 'featured': False, 'image': "https://images.unsplash.com/photo-1609592810793-abeb6c64b5c6?w=400&h=300&fit=crop"
        },
        {
            'id': 14, 'name': "Fitness Tracker Band", 'category': "Fitness",
            'price': 6649, 'tags': "fitness, tracker, band, health, monitoring, steps",
            'description': "Track steps, heart rate, and sleep patterns accurately",
            'rating': 4.4, 'review_count': 1567, 'stock': 189,
            'seasonal_weight': 1.3, 'featured': False, 'image': "https://images.unsplash.com/photo-1576243345690-4e4b79b63288?w=400&h=300&fit=crop"
        },
        {
            'id': 15, 'name': "Laptop Backpack", 'category': "Accessories",
            'price': 4149, 'tags': "backpack, laptop, travel, bag, storage, durable",
            'description': "Durable backpack with laptop compartment and USB charging",
            'rating': 4.6, 'review_count': 2341, 'stock': 278,
            'seasonal_weight': 1.0, 'featured': False, 'image': "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=400&h=300&fit=crop"
        },
        {
            'id': 16, 'name': "Smart Light Bulbs Pack", 'category': "Smart Home",
            'price': 5819, 'tags': "smart, lights, bulbs, rgb, automation, wifi",
            'description': "Color changing smart bulbs with app and voice control",
            'rating': 4.3, 'review_count': 789, 'stock': 456,
            'seasonal_weight': 1.2, 'featured': False, 'image': "https://images.unsplash.com/photo-1579033461380-adb47c3eb938?w=400&h=300&fit=crop"
        },
        {
            'id': 17, 'name': "Wireless Earbuds Pro", 'category': "Electronics",
            'price': 14949, 'tags': "earbuds, wireless, pro, audio, music, premium",
            'description': "Professional grade wireless earbuds with superior sound",
            'rating': 4.7, 'review_count': 1987, 'stock': 123,
            'seasonal_weight': 1.1, 'featured': True, 'image': "https://images.unsplash.com/photo-1599669454699-248893623440?w=400&h=300&fit=crop"
        },
        {
            'id': 18, 'name': "Yoga Block Set", 'category': "Fitness",
            'price': 2079, 'tags': "yoga, blocks, fitness, exercise, props, foam",
            'description': "High density foam yoga blocks for better alignment",
            'rating': 4.5, 'review_count': 456, 'stock': 567,
            'seasonal_weight': 1.4, 'featured': False, 'image': "https://images.unsplash.com/photo-1544367567-0f2fcb009e0b?w=400&h=300&fit=crop"
        },
        {
            'id': 19, 'name': "Tablet Stand Adjustable", 'category': "Accessories",
            'price': 2909, 'tags': "stand, tablet, adjustable, holder, desk, aluminum",
            'description': "Adjustable aluminum stand for tablets and phones",
            'rating': 4.4, 'review_count': 678, 'stock': 345,
            'seasonal_weight': 1.0, 'featured': False, 'image': "https://images.unsplash.com/photo-1586953208448-b95a79798f07?w=400&h=300&fit=crop"
        },
        {
            'id': 20, 'name': "Resistance Bands Set", 'category': "Fitness",
            'price': 3319, 'tags': "resistance, bands, fitness, workout, exercise, home-gym",
            'description': "Complete set of resistance bands for full-body workout",
            'rating': 4.6, 'review_count': 892, 'stock': 234,
            'seasonal_weight': 1.3, 'featured': False, 'image': "https://images.unsplash.com/photo-1536922246289-88c42f957773?w=400&h=300&fit=crop"
        },
        {
            'id': 21, 'name': "Smart Coffee Maker", 'category': "Kitchen",
            'price': 16599, 'tags': "coffee, maker, smart, kitchen, appliance, brewing",
            'description': "Brew perfect coffee with smartphone control and scheduling",
            'rating': 4.5, 'review_count': 567, 'stock': 89,
            'seasonal_weight': 1.1, 'featured': True, 'image': "https://images.unsplash.com/photo-1495474472287-4d71bcdd2085?w=400&h=300&fit=crop"
        },
        {
            'id': 22, 'name': "Wireless Phone Charger", 'category': "Electronics",
            'price': 3829, 'tags': "charger, wireless, phone, fast-charging, stand",
            'description': "Fast wireless charging stand with cooling technology",
            'rating': 4.3, 'review_count': 1234, 'stock': 456,
            'seasonal_weight': 1.0, 'featured': False, 'image': "https://images.unsplash.com/photo-1609592810793-abeb6c64b5c6?w=400&h=300&fit=crop"
        },
        {
            'id': 23, 'name': "Fitness Smart Scale", 'category': "Fitness",
            'price': 7479, 'tags': "scale, fitness, smart, body, composition, metrics",
            'description': "Track weight and body composition metrics with precision",
            'rating': 4.4, 'review_count': 789, 'stock': 167,
            'seasonal_weight': 1.2, 'featured': False, 'image': "https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b?w=400&h=300&fit=crop"
        },
        {
            'id': 24, 'name': "Noise Cancelling Headphones Pro", 'category': "Electronics",
            'price': 33199, 'tags': "headphones, noise-cancelling, pro, audio, premium, studio",
            'description': "Professional grade noise cancellation for studio quality sound",
            'rating': 4.9, 'review_count': 567, 'stock': 34,
            'seasonal_weight': 1.2, 'featured': True, 'image': "https://images.unsplash.com/photo-1583394838336-acd977736f90?w=400&h=300&fit=crop"
        },
        {
            'id': 25, 'name': "Yoga Wheel", 'category': "Fitness",
            'price': 2499, 'tags': "yoga, wheel, flexibility, back, exercise, stretch",
            'description': "Deep stretch and flexibility training wheel for yoga",
            'rating': 4.3, 'review_count': 345, 'stock': 278,
            'seasonal_weight': 1.4, 'featured': False, 'image': "https://images.unsplash.com/photo-1575052814086-f385e2e2ad1b?w=400&h=300&fit=crop"
        },
        {
            'id': 26, 'name': "Smart Plant Sensor", 'category': "Smart Home",
            'price': 4149, 'tags': "plant, sensor, smart, garden, monitoring, moisture",
            'description': "Monitor your plants' health and watering needs automatically",
            'rating': 4.2, 'review_count': 234, 'stock': 456,
            'seasonal_weight': 1.1, 'featured': False, 'image': "https://images.unsplash.com/photo-1598301257982-0cf01499abb2?w=400&h=300&fit=crop"
        },
        {
            'id': 27, 'name': "Gaming Chair Ergonomic", 'category': "Furniture",
            'price': 24999, 'tags': "chair, gaming, ergonomic, comfort, desk, adjustable",
            'description': "Comfortable ergonomic gaming chair with lumbar support",
            'rating': 4.6, 'review_count': 1345, 'stock': 78,
            'seasonal_weight': 1.0, 'featured': True, 'image': "https://images.unsplash.com/photo-1586953262279-8dc1b3006e2b?w=400&h=300&fit=crop"
        },
        {
            'id': 28, 'name': "Portable Monitor", 'category': "Electronics",
            'price': 20749, 'tags': "monitor, portable, display, travel, second-screen, usb-c",
            'description': "Ultra-portable second display for work and entertainment",
            'rating': 4.4, 'review_count': 567, 'stock': 123,
            'seasonal_weight': 1.1, 'featured': False, 'image': "https://images.unsplash.com/photo-1632852207896-4277a7b505a3?w=400&h=300&fit=crop"
        },
        {
            'id': 29, 'name': "Smart Doorbell", 'category': "Smart Home",
            'price': 16599, 'tags': "doorbell, smart, security, camera, video, motion",
            'description': "Video doorbell with smart notifications and two-way audio",
            'rating': 4.5, 'review_count': 892, 'stock': 189,
            'seasonal_weight': 1.2, 'featured': False, 'image': "https://images.unsplash.com/photo-1589506364542-2198080bd8f9?w=400&h=300&fit=crop"
        },
        {
            'id': 30, 'name': "Wireless Presenter", 'category': "Electronics",
            'price': 4989, 'tags': "presenter, wireless, presentation, pointer, business, laser",
            'description': "Professional wireless presentation remote with laser pointer",
            'rating': 4.3, 'review_count': 456, 'stock': 234,
            'seasonal_weight': 1.0, 'featured': False, 'image': "https://images.unsplash.com/photo-1586953208448-b95a79798f07?w=400&h=300&fit=crop"
        },
        {
            'id': 31, 'name': "Adjustable Dumbbells", 'category': "Fitness",
            'price': 24999, 'tags': "dumbbells, weights, fitness, adjustable, workout, home-gym",
            'description': "Space-saving adjustable dumbbell set for home workouts",
            'rating': 4.7, 'review_count': 678, 'stock': 89,
            'seasonal_weight': 1.3, 'featured': True, 'image': "https://images.unsplash.com/photo-1571019614244-c5c476deaa2f?w=400&h=300&fit=crop"
        },
        {
            'id': 32, 'name': "Smart Mug", 'category': "Kitchen",
            'price': 6649, 'tags': "mug, smart, temperature, coffee, tea, app-controlled",
            'description': "Temperature control smart mug keeps drinks at perfect temperature",
            'rating': 4.1, 'review_count': 345, 'stock': 278,
            'seasonal_weight': 1.1, 'featured': False, 'image': "https://images.unsplash.com/photo-1514228742587-6b155f8cf93a?w=400&h=300&fit=crop"
        },
        {
            'id': 33, 'name': "Bluetooth Beanie", 'category': "Fashion",
            'price': 4149, 'tags': "beanie, bluetooth, headphones, winter, fashion, warm",
            'description': "Winter beanie with built-in headphones and microphone",
            'rating': 4.0, 'review_count': 567, 'stock': 456,
            'seasonal_weight': 1.5, 'featured': False, 'image': "https://images.unsplash.com/photo-1576871337632-b9aef4c17ab9?w=400&h=300&fit=crop"
        },
        {
            'id': 34, 'name': "Portable Projector", 'category': "Electronics",
            'price': 16599, 'tags': "projector, portable, movie, entertainment, travel, mini",
            'description': "Mini portable projector for movies and presentations anywhere",
            'rating': 4.3, 'review_count': 789, 'stock': 123,
            'seasonal_weight': 1.1, 'featured': False, 'image': "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=400&h=300&fit=crop"
        },
        {
            'id': 35, 'name': "Smart Jump Rope", 'category': "Fitness",
            'price': 5819, 'tags': "jump, rope, smart, fitness, cardio, counting",
            'description': "Track your cardio workouts with smart counting and app sync",
            'rating': 4.4, 'review_count': 234, 'stock': 345,
            'seasonal_weight': 1.3, 'featured': False, 'image': "https://images.unsplash.com/photo-1536922246289-88c42f957773?w=400&h=300&fit=crop"
        },
        {
            'id': 36, 'name': "Wireless Security Camera", 'category': "Smart Home",
            'price': 10799, 'tags': "camera, security, wireless, monitoring, smart, night-vision",
            'description': "HD wireless home security camera with night vision",
            'rating': 4.5, 'review_count': 1345, 'stock': 278,
            'seasonal_weight': 1.2, 'featured': False, 'image': "https://images.unsplash.com/photo-1558618047-3c8c76ca7d13?w=400&h=300&fit=crop"
        },
        {
            'id': 37, 'name': "Laptop Cooling Pad", 'category': "Electronics",
            'price': 3319, 'tags': "cooling, pad, laptop, stand, temperature, usb",
            'description': "Keep your laptop cool during intensive use with dual fans",
            'rating': 4.2, 'review_count': 892, 'stock': 456,
            'seasonal_weight': 1.0, 'featured': False, 'image': "https://images.unsplash.com/photo-1593640408182-31c70c8268f5?w=400&h=300&fit=crop"
        },
        {
            'id': 38, 'name': "Smart Water Bottle 2.0", 'category': "Fitness",
            'price': 4989, 'tags': "water, bottle, smart, hydration, tracking, app",
            'description': "Advanced hydration tracking with app integration and reminders",
            'rating': 4.3, 'review_count': 567, 'stock': 234,
            'seasonal_weight': 1.1, 'featured': False, 'image': "https://images.unsplash.com/photo-1602143407151-7111542de6e8?w=400&h=300&fit=crop"
        },
        {
            'id': 39, 'name': "Wireless Barcode Scanner", 'category': "Electronics",
            'price': 7479, 'tags': "barcode, scanner, wireless, inventory, business, retail",
            'description': "Portable wireless barcode scanner for inventory management",
            'rating': 4.1, 'review_count': 234, 'stock': 189,
            'seasonal_weight': 1.0, 'featured': False, 'image': "https://images.unsplash.com/photo-1586953208448-b95a79798f07?w=400&h=300&fit=crop"
        },
        {
            'id': 40, 'name': "Fitness Massage Gun", 'category': "Fitness",
            'price': 12499, 'tags': "massage, gun, fitness, recovery, muscle, percussion",
            'description': "Deep tissue percussion massage therapy for muscle recovery",
            'rating': 4.6, 'review_count': 789, 'stock': 156,
            'seasonal_weight': 1.3, 'featured': True, 'image': "https://images.unsplash.com/photo-1571019614244-c5c476deaa2f?w=400&h=300&fit=crop"
        },
        {
            'id': 41, 'name': "Smart Notebook", 'category': "Office",
            'price': 2909, 'tags': "notebook, smart, digital, notes, reusable, app",
            'description': "Reusable smart notebook with digital saving and cloud sync",
            'rating': 4.2, 'review_count': 456, 'stock': 345,
            'seasonal_weight': 1.0, 'featured': False, 'image': "https://images.unsplash.com/photo-1513475382585-d06e58bcb0e0?w=400&h=300&fit=crop"
        },
        {
            'id': 42, 'name': "Wireless Keyboard Mouse Combo", 'category': "Electronics",
            'price': 6649, 'tags': "keyboard, mouse, wireless, combo, desktop, productivity",
            'description': "Complete wireless desktop set for home and office use",
            'rating': 4.4, 'review_count': 1345, 'stock': 278,
            'seasonal_weight': 1.0, 'featured': False, 'image': "https://images.unsplash.com/photo-1527864550417-7fd91fc51a46?w=400&h=300&fit=crop"
        },
        {
            'id': 43, 'name': "Yoga Straps Set", 'category': "Fitness",
            'price': 1659, 'tags': "yoga, straps, flexibility, exercise, props, cotton",
            'description': "Cotton yoga straps for deeper stretches and better alignment",
            'rating': 4.5, 'review_count': 345, 'stock': 567,
            'seasonal_weight': 1.4, 'featured': False, 'image': "https://images.unsplash.com/photo-1599901860904-17e6ed7083a0?w=400&h=300&fit=crop"
        },
        {
            'id': 44, 'name': "Smart Thermostat", 'category': "Smart Home",
            'price': 20749, 'tags': "thermostat, smart, temperature, home, automation, energy",
            'description': "Learn your schedule and save energy with smart temperature control",
            'rating': 4.7, 'review_count': 892, 'stock': 123,
            'seasonal_weight': 1.2, 'featured': True, 'image': "https://images.unsplash.com/photo-1609081219090-a6d81d3085bf?w=400&h=300&fit=crop"
        },
        {
            'id': 45, 'name': "Portable SSD 1TB", 'category': "Electronics",
            'price': 12499, 'tags': "ssd, portable, storage, fast, data, usb-c",
            'description': "High-speed portable solid state drive for fast data transfer",
            'rating': 4.8, 'review_count': 567, 'stock': 234,
            'seasonal_weight': 1.0, 'featured': False, 'image': "https://images.unsplash.com/photo-1592899677977-9c10ca588bbd?w=400&h=300&fit=crop"
        },
        {
            'id': 46, 'name': "Fitness Balance Board", 'category': "Fitness",
            'price': 4149, 'tags': "balance, board, fitness, core, stability, workout",
            'description': "Improve balance and core strength with wobble board",
            'rating': 4.3, 'review_count': 234, 'stock': 345,
            'seasonal_weight': 1.3, 'featured': False, 'image': "https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b?w=400&h=300&fit=crop"
        },
        {
            'id': 47, 'name': "Smart Lock", 'category': "Smart Home",
            'price': 16599, 'tags': "lock, smart, security, door, keyless, fingerprint",
            'description': "Keyless entry with smartphone control and fingerprint access",
            'rating': 4.5, 'review_count': 678, 'stock': 189,
            'seasonal_weight': 1.2, 'featured': False, 'image': "https://images.unsplash.com/photo-1558618047-3c8c76ca7d13?w=400&h=300&fit=crop"
        },
        {
            'id': 48, 'name': "Wireless Microphone", 'category': "Electronics",
            'price': 10799, 'tags': "microphone, wireless, audio, recording, streaming, lavalier",
            'description': "Professional wireless microphone for content creators and streaming",
            'rating': 4.4, 'review_count': 456, 'stock': 123,
            'seasonal_weight': 1.1, 'featured': False, 'image': "https://images.unsplash.com/photo-1589506364542-2198080bd8f9?w=400&h=300&fit=crop"
        },
        {
            'id': 49, 'name': "Meditation Cushion", 'category': "Fitness",
            'price': 3319, 'tags': "meditation, cushion, zen, comfort, yoga, buckwheat",
            'description': "Comfortable buckwheat cushion for meditation practice",
            'rating': 4.6, 'review_count': 345, 'stock': 456,
            'seasonal_weight': 1.4, 'featured': False, 'image': "https://images.unsplash.com/photo-1544367567-0f2fcb009e0b?w=400&h=300&fit=crop"
        },
        {
            'id': 50, 'name': "Smart Air Purifier", 'category': "Smart Home",
            'price': 14949, 'tags': "air, purifier, smart, clean, health, hepa",
            'description': "Monitor and improve your indoor air quality with HEPA filtration",
            'rating': 4.5, 'review_count': 789, 'stock': 167,
            'seasonal_weight': 1.3, 'featured': True, 'image': "https://images.unsplash.com/photo-1581093458791-2b8c6f4bf6f3?w=400&h=300&fit=crop"
        }
    ]
    
    return pd.DataFrame(products)

def generate_sample_users():
    """Generate sample user profiles with browsing and purchase history"""
    return {
        'user1': {
            'name': 'Alex Johnson',
            'email': 'alex@example.com',
            'browsing_history': ['laptop', 'headphones', 'fitness tracker', 'smart watch'],
            'purchase_history': [1, 3, 7, 15],
            'favorite_categories': ['Electronics', 'Fitness'],
            'search_history': [
                {'query': 'wireless headphones', 'timestamp': datetime.now() - timedelta(days=2)},
                {'query': 'gaming laptop', 'timestamp': datetime.now() - timedelta(days=5)},
                {'query': 'fitness watch', 'timestamp': datetime.now() - timedelta(days=7)}
            ]
        },
        'user2': {
            'name': 'Sarah Miller',
            'email': 'sarah@example.com',
            'browsing_history': ['yoga mat', 'fitness band', 'smart home'],
            'purchase_history': [6, 14, 22, 35],
            'favorite_categories': ['Fitness', 'Smart Home'],
            'search_history': [
                {'query': 'yoga accessories', 'timestamp': datetime.now() - timedelta(days=1)},
                {'query': 'smart lights', 'timestamp': datetime.now() - timedelta(days=3)}
            ]
        },
        'user3': {
            'name': 'Mike Chen',
            'email': 'mike@example.com',
            'browsing_history': ['gaming mouse', 'mechanical keyboard', 'monitor'],
            'purchase_history': [4, 8, 11, 27],
            'favorite_categories': ['Electronics'],
            'search_history': [
                {'query': 'gaming equipment', 'timestamp': datetime.now() - timedelta(days=1)},
                {'query': '4k monitor', 'timestamp': datetime.now() - timedelta(days=4)}
            ]
        }
    }