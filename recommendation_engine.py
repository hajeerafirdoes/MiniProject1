import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.preprocessing import MinMaxScaler
from datetime import datetime
import random
from data.sample_data import generate_sample_products, generate_sample_users

class RecommendationEngine:
    def __init__(self):
        self.products = generate_sample_products()
        self.user_profiles = generate_sample_users()
        self.vectorizer = TfidfVectorizer(stop_words='english', max_features=1000)
        self.scaler = MinMaxScaler()
        self.build_similarity_matrix()
        self.initialize_user_preferences()
    
    def build_similarity_matrix(self):
        """Build TF-IDF similarity matrix for content-based filtering"""
        product_features = self.products['tags'] + ' ' + self.products['category'] + ' ' + self.products['name']
        self.tfidf_matrix = self.vectorizer.fit_transform(product_features)
        self.cosine_sim = cosine_similarity(self.tfidf_matrix, self.tfidf_matrix)
    
    def initialize_user_preferences(self):
        """Initialize user preference vectors"""
        self.user_preferences = {}
        for user_id, user_data in self.user_profiles.items():
            # Create preference vector based on purchase history and browsing
            preference_vector = np.zeros(len(self.products))
            
            # Weight purchases higher than browsing
            for product_id in user_data.get('purchase_history', []):
                if product_id in self.products['id'].values:
                    product_idx = self.products[self.products['id'] == product_id].index[0]
                    preference_vector[product_idx] += 2.0
            
            # Add browsing history with lower weight
            for browse_term in user_data.get('browsing_history', []):
                for idx, product in self.products.iterrows():
                    if browse_term.lower() in product['tags'].lower() or browse_term.lower() in product['name'].lower():
                        preference_vector[idx] += 0.5
            
            self.user_preferences[user_id] = preference_vector
    
    def get_content_based_recommendations(self, product_ids, top_n=10):
        """Get content-based recommendations using cosine similarity"""
        similar_indices = []
        
        for pid in product_ids:
            if pid in self.products['id'].values:
                product_idx = self.products[self.products['id'] == pid].index[0]
                similar_scores = list(enumerate(self.cosine_sim[product_idx]))
                similar_scores = sorted(similar_scores, key=lambda x: x[1], reverse=True)[1:top_n+1]
                similar_indices.extend([idx for idx, score in similar_scores])
        
        # Remove duplicates and already interacted products
        similar_indices = [idx for idx in similar_indices 
                          if self.products.iloc[idx]['id'] not in product_ids]
        
        return list(set(similar_indices))[:top_n]
    
    def get_collaborative_filtering_recommendations(self, user_id, top_n=10):
        """Get recommendations based on user similarity"""
        if user_id not in self.user_preferences:
            return []
        
        user_vector = self.user_preferences[user_id]
        recommendations = []
        
        for other_user_id, other_vector in self.user_preferences.items():
            if other_user_id != user_id:
                similarity = np.dot(user_vector, other_vector) / (
                    np.linalg.norm(user_vector) * np.linalg.norm(other_vector) + 1e-8
                )
                
                if similarity > 0.1:  # Minimum similarity threshold
                    other_user_data = self.user_profiles[other_user_id]
                    for product_id in other_user_data.get('purchase_history', []):
                        if (product_id not in self.user_profiles[user_id].get('purchase_history', []) and
                            product_id in self.products['id'].values):
                            product_idx = self.products[self.products['id'] == product_id].index[0]
                            recommendations.append((product_idx, similarity))
        
        # Sort by similarity and return top N
        recommendations.sort(key=lambda x: x[1], reverse=True)
        return [idx for idx, score in recommendations[:top_n]]
    
    def get_seasonal_boost(self):
        """Apply seasonal weighting to products based on current month"""
        current_month = datetime.now().month
        
        seasonal_boosts = {
            # January - Fitness and Electronics
            1: {'Fitness': 1.6, 'Electronics': 1.2, 'Smart Home': 1.0},
            # February - Valentine's day, Fashion
            2: {'Fashion': 1.5, 'Electronics': 1.1, 'Fitness': 1.3},
            # March - Spring fitness
            3: {'Fitness': 1.4, 'Smart Home': 1.1, 'Electronics': 1.0},
            # April - Spring cleaning
            4: {'Smart Home': 1.3, 'Fitness': 1.2, 'Kitchen': 1.4},
            # May - Outdoor and fitness
            5: {'Fitness': 1.5, 'Electronics': 1.1, 'Outdoor': 1.6},
            # June - Summer activities
            6: {'Fitness': 1.4, 'Electronics': 1.2, 'Fashion': 1.3},
            # July - Summer electronics
            7: {'Electronics': 1.3, 'Fitness': 1.2, 'Smart Home': 1.1},
            # August - Back to school
            8: {'Electronics': 1.5, 'Office': 1.4, 'Fitness': 1.2},
            # September - Fall fitness
            9: {'Fitness': 1.4, 'Electronics': 1.2, 'Smart Home': 1.1},
            # October - Pre-holiday
            10: {'Electronics': 1.3, 'Smart Home': 1.2, 'Fitness': 1.1},
            # November - Black Friday
            11: {'Electronics': 1.8, 'Smart Home': 1.5, 'Fitness': 1.3},
            # December - Holiday season
            12: {'Electronics': 1.7, 'Smart Home': 1.4, 'Fashion': 1.6}
        }
        
        return seasonal_boosts.get(current_month, {'Electronics': 1.0, 'Fitness': 1.0, 'Smart Home': 1.0})
    
    def calculate_match_score(self, product, user_id, seasonal_boost):
        """Calculate personalized match score for a product"""
        base_score = random.randint(70, 95)
        
        # Category preference boost
        user_categories = self.user_profiles.get(user_id, {}).get('favorite_categories', [])
        if product['category'] in user_categories:
            base_score += 10
        
        # Seasonal boost
        category_boost = seasonal_boost.get(product['category'], 1.0)
        base_score = int(base_score * category_boost)
        
        # Rating boost
        if product['rating'] >= 4.5:
            base_score += 5
        elif product['rating'] >= 4.0:
            base_score += 3
        
        # Popularity boost (based on review count)
        if product['review_count'] > 1000:
            base_score += 3
        
        return min(98, base_score)
    
    def get_recommendation_reason(self, product, user_id):
        """Generate personalized reason for recommendation"""
        user_data = self.user_profiles.get(user_id, {})
        purchase_history = user_data.get('purchase_history', [])
        browsing_history = user_data.get('browsing_history', [])
        
        reasons = [
            "Based on your browsing history",
            "Similar to products you've purchased",
            "Popular among users with similar interests",
            "Trending in your favorite categories",
            "Frequently bought together with your items",
            "New arrival in categories you love",
            "Highly rated in your preferred brands",
            "Seasonal favorite matching your style"
        ]
        
        # More personalized reasons
        if any(browse_term.lower() in product['name'].lower() or 
               browse_term.lower() in product['tags'].lower() 
               for browse_term in browsing_history):
            return "Based on your recent searches"
        
        if product['category'] in user_data.get('favorite_categories', []):
            return "From your favorite categories"
        
        return random.choice(reasons)
    
    def search_products(self, query, category=None, max_price=None, min_rating=0):
        """Advanced product search with filters"""
        query = query.lower()
        
        # Search in name, tags, and description
        mask = (self.products['name'].str.lower().str.contains(query) |
                self.products['tags'].str.lower().str.contains(query) |
                self.products['description'].str.lower().str.contains(query))
        
        results = self.products[mask]
        
        # Apply filters
        if category:
            results = results[results['category'] == category]
        if max_price:
            results = results[results['price'] <= max_price]
        if min_rating:
            results = results[results['rating'] >= min_rating]
        
        return results
    
    def generate_recommendations(self, user_id, top_n=12):
        """Generate personalized recommendations using hybrid approach"""
        user_data = self.user_profiles.get(user_id, self.user_profiles['user1'])
        
        # Get content-based recommendations
        content_indices = self.get_content_based_recommendations(
            user_data.get('purchase_history', []), top_n
        )
        
        # Get collaborative filtering recommendations
        collab_indices = self.get_collaborative_filtering_recommendations(user_id, top_n)
        
        # Combine recommendations (weight content-based higher)
        all_indices = content_indices + collab_indices[:top_n//2]
        
        # Apply seasonal trends
        seasonal_boost = self.get_seasonal_boost()
        
        recommendations = []
        for idx in all_indices[:top_n*2]:  # Get more initially for filtering
            product = self.products.iloc[idx]
            
            # Skip if already purchased
            if product['id'] in user_data.get('purchase_history', []):
                continue
            
            match_score = self.calculate_match_score(product, user_id, seasonal_boost)
            reason = self.get_recommendation_reason(product, user_id)
            
            recommendation = {
                'id': int(product['id']),
                'name': product['name'],
                'category': product['category'],
                'price': float(product['price']),
                'rating': float(product['rating']),
                'review_count': int(product['review_count']),
                'description': product['description'],
                'image': product['image'],
                'reason': reason,
                'matchScore': match_score,
                'featured': bool(product['featured']),
                'stock': int(product['stock'])
            }
            recommendations.append(recommendation)
        
        # Remove duplicates and sort by match score
        seen_ids = set()
        unique_recommendations = []
        for rec in recommendations:
            if rec['id'] not in seen_ids:
                seen_ids.add(rec['id'])
                unique_recommendations.append(rec)
        
        unique_recommendations.sort(key=lambda x: x['matchScore'], reverse=True)
        return unique_recommendations[:top_n]
    
    def add_to_user_history(self, user_id, search_query):
        """Add search query to user's search history"""
        if user_id in self.user_profiles:
            self.user_profiles[user_id]['search_history'].insert(0, {
                'query': search_query,
                'timestamp': datetime.now()
            })
            # Keep only last 20 searches
            self.user_profiles[user_id]['search_history'] = self.user_profiles[user_id]['search_history'][:20]
    
    def get_user_search_history(self, user_id):
        """Get user's search history"""
        if user_id in self.user_profiles:
            return [item['query'] for item in self.user_profiles[user_id]['search_history']]
        return []
    
    def clear_user_history(self, user_id):
        """Clear user's search history"""
        if user_id in self.user_profiles:
            self.user_profiles[user_id]['search_history'] = []
            return True
        return False