import React, { useState, useEffect } from 'react';
import { Search, ShoppingBag, Clock, TrendingUp, User, Sparkles, LogOut, History, Grid, List, Loader } from 'lucide-react';
import SearchBar from './SearchBar';
import ProductCard from './ProductCard';
import { products } from '../data/products';

const Dashboard = ({ user, onLogout }) => {
  const [recommendations, setRecommendations] = useState([]);
  const [loading, setLoading] = useState(false);
  const [searchResults, setSearchResults] = useState([]);
  const [searchHistory, setSearchHistory] = useState([]);
  const [activeTab, setActiveTab] = useState('recommendations');
  const [viewMode, setViewMode] = useState('grid');
  const [apiError, setApiError] = useState('');

  // Debug: Check products data on load
  useEffect(() => {
    console.log('=== PRODUCTS DEBUG INFO ===');
    console.log('Total products:', products.length);
    
    // Check specific products with image issues
    const problemProducts = products.filter(p => p.id === 9 || p.id === 10);
    problemProducts.forEach(product => {
      console.log(`Product ${product.id}: ${product.name}`);
      console.log(`Image path: ${product.image}`);
      console.log(`Category: ${product.category}`);
      console.log(`Featured: ${product.featured}`);
    });
    
    console.log('=== END DEBUG INFO ===');
  }, []);

  // Mock user data for fallback
  const userProfile = {
    name: user?.name || 'Alex Johnson',
    recentSearches: ['laptop', 'headphones', 'fitness tracker', 'smart watch', 'smart home'],
    favoriteCategories: ['Electronics', 'Fitness', 'Smart Home']
  };

  // FIXED: Mock recommendations that include products with images
  const mockRecommendations = [
    // Force include specific products you want to see
    products.find(p => p.id === 9),  // Smart Home Hub
    products.find(p => p.id === 10), // Noise Cancelling Earbuds
    products.find(p => p.id === 1),  // Headphones
    products.find(p => p.id === 2),  // MacBook
    products.find(p => p.id === 3),  // Fitness Watch
    products.find(p => p.id === 7),  // Smart TV
    products.find(p => p.id === 24), // Headphones Pro
    products.find(p => p.id === 27), // Gaming Chair
    products.find(p => p.id === 31), // Dumbbells
    products.find(p => p.id === 40), // Massage Gun
    products.find(p => p.id === 44), // Thermostat
    products.find(p => p.id === 50), // Air Purifier
  ].filter(Boolean); // Remove any undefined products

  // Debug: Check mock recommendations
  useEffect(() => {
    console.log('=== MOCK RECOMMENDATIONS DEBUG ===');
    console.log('Mock recommendations count:', mockRecommendations.length);
    mockRecommendations.forEach(rec => {
      console.log(`Mock Rec: ${rec.name} | ID: ${rec.id} | Image: ${rec.image}`);
    });
  }, []);

  // Fetch recommendations from backend
  const fetchRecommendations = async () => {
    setLoading(true);
    setApiError('');
    try {
      const token = localStorage.getItem('token');
      console.log('Token for API:', token);
      
      const response = await fetch('http://localhost:5000/api/recommendations', {
        headers: {
          'Authorization': `Bearer ${token}`
        }
      });
      
      // Check if response is ok
      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }
      
      const data = await response.json();
      
      if (data.success) {
        console.log('Backend recommendations:', data.recommendations);
        // Map backend IDs to local products to ensure proper images
        const localRecommendations = data.recommendations.map(rec => 
          products.find(p => p.id === rec.id) || rec
        );
        setRecommendations(localRecommendations);
      } else {
        console.log('Using mock recommendations');
        setRecommendations(mockRecommendations);
      }
    } catch (error) {
      console.error('Failed to fetch recommendations from backend, using mock data:', error);
      setApiError('Using demo data - backend not connected');
      setRecommendations(mockRecommendations);
    } finally {
      setLoading(false);
    }
  };

  // Fetch user search history from backend
  const fetchSearchHistory = async () => {
    try {
      const token = localStorage.getItem('token');
      const response = await fetch('http://localhost:5000/api/user/history', {
        headers: {
          'Authorization': `Bearer ${token}`
        }
      });
      
      const data = await response.json();
      
      if (data.success) {
        setSearchHistory(data.search_history || []);
      }
    } catch (error) {
      console.error('Failed to fetch search history:', error);
      // Use mock history as fallback
      setSearchHistory(userProfile.recentSearches);
    }
  };

  const handleSearch = async (query) => {
    if (query.trim()) {
      // Add to search history
      setSearchHistory(prev => {
        const filtered = prev.filter(term => term.toLowerCase() !== query.toLowerCase());
        return [query, ...filtered].slice(0, 10);
      });

      try {
        // Try backend search first
        const token = localStorage.getItem('token');
        const response = await fetch(`http://localhost:5000/api/products/search?q=${encodeURIComponent(query)}`, {
          headers: {
            'Authorization': `Bearer ${token}`
          }
        });
        
        const data = await response.json();
        
        if (data.success) {
          setSearchResults(data.results);
        } else {
          // Fallback to frontend search
          const results = products.filter(product =>
            product.name.toLowerCase().includes(query.toLowerCase()) ||
            product.category.toLowerCase().includes(query.toLowerCase()) ||
            product.tags.toLowerCase().includes(query.toLowerCase())
          );
          setSearchResults(results);
        }
      } catch (error) {
        console.error('Backend search failed, using frontend search:', error);
        // Fallback to frontend search
        const results = products.filter(product =>
          product.name.toLowerCase().includes(query.toLowerCase()) ||
          product.category.toLowerCase().includes(query.toLowerCase()) ||
          product.tags.toLowerCase().includes(query.toLowerCase())
        );
        setSearchResults(results);
      }
      
      setActiveTab('search');
    }
  };

  const handleClearHistory = async () => {
    try {
      const token = localStorage.getItem('token');
      await fetch('http://localhost:5000/api/user/history/clear', {
        method: 'DELETE',
        headers: {
          'Authorization': `Bearer ${token}`
        }
      });
      setSearchHistory([]);
    } catch (error) {
      console.error('Failed to clear history:', error);
      setSearchHistory([]);
    }
  };

  const handleAddToCart = (product) => {
    // Add to cart logic here
    console.log('Added to cart:', product.name);
    // You can implement actual cart functionality here
  };

  const handleViewDetails = (product) => {
    // View details logic here
    console.log('View details:', product.name);
    // You can implement product detail modal here
  };

  useEffect(() => {
    fetchRecommendations();
    fetchSearchHistory();
  }, [user]);

  // Debug: Check what's in recommendations
  useEffect(() => {
    if (recommendations.length > 0) {
      console.log('=== CURRENT RECOMMENDATIONS ===');
      recommendations.forEach(rec => {
        console.log(`Current Rec: ${rec.name} | ID: ${rec.id} | Image: ${rec.image}`);
      });
    }
  }, [recommendations]);

  const renderProducts = (productsToRender) => (
    <div className={`
      ${viewMode === 'grid' 
        ? 'grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6'
        : 'space-y-4'
      }`}
    >
      {productsToRender.map((product) => (
        <ProductCard
          key={product.id}
          product={product}
          onAddToCart={handleAddToCart}
          onViewDetails={handleViewDetails}
        />
      ))}
    </div>
  );

  // Get smart home products for featured section
  const smartHomeProducts = products.filter(product => 
    product.category === 'Smart Home'
  );

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 via-blue-50 to-indigo-100">
      {/* Header */}
      <header className="bg-white/80 backdrop-blur-md border-b border-gray-200 sticky top-0 z-50">
        <div className="container mx-auto px-4 py-4">
          <div className="flex items-center justify-between">
            {/* Logo */}
            <div className="flex items-center space-x-3">
              <div className="bg-gradient-to-r from-indigo-500 to-purple-600 p-2 rounded-xl">
                <ShoppingBag className="text-white" size={28} />
              </div>
              <div>
                <h1 className="text-2xl font-bold bg-gradient-to-r from-indigo-600 to-purple-600 bg-clip-text text-transparent">
                  SmartShop
                </h1>
                <p className="text-xs text-gray-500">AI-Powered Recommendations</p>
              </div>
            </div>
            
            {/* Search Bar */}
            <div className="flex-1 max-w-2xl mx-8">
              <SearchBar 
                onSearch={handleSearch}
                searchHistory={searchHistory}
                onClearHistory={handleClearHistory}
              />
            </div>
            
            {/* User Menu */}
            <div className="flex items-center space-x-4">
              <div className="flex items-center space-x-3 bg-white border border-gray-200 rounded-2xl px-4 py-2">
                <div className="bg-gradient-to-r from-indigo-500 to-purple-600 w-8 h-8 rounded-full flex items-center justify-center">
                  <User size={16} className="text-white" />
                </div>
                <div>
                  <span className="font-medium text-gray-700 block leading-tight">{userProfile.name}</span>
                  <span className="text-xs text-gray-500 block leading-tight">Personalized</span>
                </div>
              </div>
              <button
                onClick={onLogout}
                className="p-2 text-gray-500 hover:text-gray-700 transition-colors"
                title="Logout"
              >
                <LogOut size={20} />
              </button>
            </div>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="container mx-auto px-4 py-8">
        {/* Debug Info - Temporary */}
        <div className="bg-blue-50 border border-blue-200 rounded-xl p-4 mb-6">
          <div className="flex items-center justify-between">
            <div>
              <h4 className="font-semibold text-blue-800">Debug Info</h4>
              <p className="text-blue-600 text-sm">
                Products loaded: {products.length} | 
                Smart Home devices: {smartHomeProducts.length} |
                Recommendations: {recommendations.length} |
                Check console for details
              </p>
            </div>
            <div className="flex gap-2">
              <button 
                onClick={() => handleSearch('smart home')}
                className="bg-blue-500 text-white px-3 py-1 rounded-lg text-sm hover:bg-blue-600"
              >
                Test Search
              </button>
              <button 
                onClick={() => console.log('Current recommendations:', recommendations)}
                className="bg-green-500 text-white px-3 py-1 rounded-lg text-sm hover:bg-green-600"
              >
                Log Recs
              </button>
            </div>
          </div>
        </div>

        {/* API Error Alert */}
        {apiError && (
          <div className="bg-yellow-50 border border-yellow-200 rounded-xl p-4 mb-6">
            <div className="flex items-center">
              <Sparkles size={20} className="text-yellow-600 mr-2" />
              <span className="text-yellow-800 text-sm">{apiError}</span>
            </div>
          </div>
        )}

        {/* Tabs */}
        <div className="flex items-center justify-between mb-8">
          <div className="flex space-x-1 bg-white/80 backdrop-blur-sm rounded-2xl p-1 border border-gray-200">
            <button
              onClick={() => setActiveTab('recommendations')}
              className={`px-6 py-3 rounded-xl font-semibold transition-all ${
                activeTab === 'recommendations'
                  ? 'bg-gradient-to-r from-indigo-500 to-purple-600 text-white shadow-lg'
                  : 'text-gray-600 hover:text-gray-800'
              }`}
            >
              <div className="flex items-center space-x-2">
                <Sparkles size={18} />
                <span>For You</span>
              </div>
            </button>
            <button
              onClick={() => setActiveTab('search')}
              className={`px-6 py-3 rounded-xl font-semibold transition-all ${
                activeTab === 'search'
                  ? 'bg-gradient-to-r from-indigo-500 to-purple-600 text-white shadow-lg'
                  : 'text-gray-600 hover:text-gray-800'
              }`}
            >
              <div className="flex items-center space-x-2">
                <Search size={18} />
                <span>Search Results</span>
                {activeTab === 'search' && searchResults.length > 0 && (
                  <span className="bg-white/20 px-2 py-1 rounded-full text-xs">
                    {searchResults.length}
                  </span>
                )}
              </div>
            </button>
            <button
              onClick={() => setActiveTab('history')}
              className={`px-6 py-3 rounded-xl font-semibold transition-all ${
                activeTab === 'history'
                  ? 'bg-gradient-to-r from-indigo-500 to-purple-600 text-white shadow-lg'
                  : 'text-gray-600 hover:text-gray-800'
              }`}
            >
              <div className="flex items-center space-x-2">
                <History size={18} />
                <span>History</span>
                {searchHistory.length > 0 && (
                  <span className="bg-white/20 px-2 py-1 rounded-full text-xs">
                    {searchHistory.length}
                  </span>
                )}
              </div>
            </button>
          </div>

          {/* View Toggle */}
          <div className="flex bg-white/80 backdrop-blur-sm rounded-2xl p-1 border border-gray-200">
            <button
              onClick={() => setViewMode('grid')}
              className={`p-2 rounded-lg ${
                viewMode === 'grid' 
                  ? 'bg-indigo-500 text-white' 
                  : 'text-gray-600 hover:text-gray-800'
              }`}
              title="Grid View"
            >
              <Grid size={18} />
            </button>
            <button
              onClick={() => setViewMode('list')}
              className={`p-2 rounded-lg ${
                viewMode === 'list' 
                  ? 'bg-indigo-500 text-white' 
                  : 'text-gray-600 hover:text-gray-800'
              }`}
              title="List View"
            >
              <List size={18} />
            </button>
          </div>
        </div>

        {/* Content */}
        {activeTab === 'recommendations' && (
          <div>
            {/* Hero Section */}
            <div className="text-center mb-12">
              <h2 className="text-5xl font-bold text-gray-800 mb-4">
                Personalized Just For You 
                <span className="text-indigo-600"> ✨</span>
              </h2>
              <p className="text-xl text-gray-600 max-w-2xl mx-auto">
                Discover products tailored to your taste, powered by intelligent AI recommendations
              </p>
            </div>

            {/* Smart Home Featured Section */}
            {smartHomeProducts.length > 0 && (
              <div className="mb-12">
                <div className="flex items-center space-x-2 mb-6">
                  <div className="bg-gradient-to-r from-green-500 to-blue-500 p-2 rounded-lg">
                    <Sparkles size={20} className="text-white" />
                  </div>
                  <h3 className="text-2xl font-bold text-gray-800">Smart Home Ecosystem</h3>
                  <span className="bg-gradient-to-r from-green-100 to-blue-100 text-green-700 px-3 py-1 rounded-full text-sm font-medium">
                    {smartHomeProducts.length} devices
                  </span>
                </div>
                {renderProducts(smartHomeProducts.slice(0, 4))}
              </div>
            )}

            {/* Recent Searches */}
            {searchHistory.length > 0 && (
              <div className="mb-8">
                <div className="flex items-center space-x-2 mb-4">
                  <Clock className="text-indigo-600" size={20} />
                  <h3 className="text-lg font-semibold text-gray-800">Your Recent Interests</h3>
                </div>
                <div className="flex flex-wrap gap-2">
                  {searchHistory.slice(0, 5).map((search, index) => (
                    <span 
                      key={index}
                      className="bg-white border border-gray-200 px-4 py-2 rounded-full text-sm font-medium text-gray-700 hover:border-indigo-300 hover:text-indigo-700 transition-colors cursor-pointer"
                      onClick={() => handleSearch(search)}
                    >
                      {search}
                    </span>
                  ))}
                </div>
              </div>
            )}

            {/* Recommendations */}
            <div>
              <div className="flex items-center space-x-2 mb-6">
                <TrendingUp className="text-indigo-600" size={24} />
                <h3 className="text-2xl font-bold text-gray-800">Recommended Products</h3>
                <span className="bg-indigo-100 text-indigo-700 px-3 py-1 rounded-full text-sm font-medium">
                  {loading ? '...' : recommendations.length} items
                </span>
              </div>

              {loading ? (
                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
                  {[1, 2, 3, 4, 5, 6, 7, 8].map((item) => (
                    <div key={item} className="bg-white rounded-2xl shadow-lg p-4 animate-pulse">
                      <div className="bg-gray-300 h-48 rounded-xl mb-4"></div>
                      <div className="bg-gray-300 h-4 rounded mb-2"></div>
                      <div className="bg-gray-300 h-4 rounded w-2/3 mb-4"></div>
                      <div className="bg-gray-300 h-10 rounded"></div>
                    </div>
                  ))}
                </div>
              ) : recommendations.length > 0 ? (
                renderProducts(recommendations)
              ) : (
                <div className="text-center py-12">
                  <Sparkles size={48} className="text-gray-400 mx-auto mb-4" />
                  <h4 className="text-xl font-semibold text-gray-600 mb-2">No recommendations yet</h4>
                  <p className="text-gray-500">Start browsing and searching to get personalized recommendations</p>
                </div>
              )}
            </div>
          </div>
        )}

        {activeTab === 'search' && (
          <div>
            <div className="flex items-center justify-between mb-6">
              <h3 className="text-2xl font-bold text-gray-800">
                Search Results
                <span className="text-indigo-600 ml-2">({searchResults.length} found)</span>
              </h3>
            </div>
            {searchResults.length > 0 ? (
              renderProducts(searchResults)
            ) : (
              <div className="text-center py-12">
                <Search size={48} className="text-gray-400 mx-auto mb-4" />
                <h4 className="text-xl font-semibold text-gray-600 mb-2">No products found</h4>
                <p className="text-gray-500">Try searching for something else</p>
              </div>
            )}
          </div>
        )}

        {activeTab === 'history' && (
          <div>
            <div className="flex items-center justify-between mb-6">
              <h3 className="text-2xl font-bold text-gray-800">Search History</h3>
              {searchHistory.length > 0 && (
                <button
                  onClick={handleClearHistory}
                  className="text-red-600 hover:text-red-700 font-medium text-sm"
                >
                  Clear All History
                </button>
              )}
            </div>
            {searchHistory.length > 0 ? (
              <div className="bg-white rounded-2xl shadow-lg p-6">
                <div className="space-y-3">
                  {searchHistory.map((term, index) => (
                    <div key={index} className="flex items-center justify-between p-3 hover:bg-gray-50 rounded-lg transition-colors">
                      <div className="flex items-center space-x-3">
                        <Clock size={16} className="text-gray-400" />
                        <span className="font-medium text-gray-700">{term}</span>
                      </div>
                      <button
                        onClick={() => handleSearch(term)}
                        className="text-indigo-600 hover:text-indigo-700 font-medium text-sm"
                      >
                        Search Again
                      </button>
                    </div>
                  ))}
                </div>
              </div>
            ) : (
              <div className="text-center py-12">
                <History size={48} className="text-gray-400 mx-auto mb-4" />
                <h4 className="text-xl font-semibold text-gray-600 mb-2">No search history</h4>
                <p className="text-gray-500">Your search history will appear here</p>
              </div>
            )}
          </div>
        )}
      </main>
    </div>
  );
};

export default Dashboard;