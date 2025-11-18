import React, { useState } from 'react';
import { Search, X, Clock, TrendingUp } from 'lucide-react';

const SearchBar = ({ onSearch, searchHistory, onClearHistory }) => {
  const [query, setQuery] = useState('');
  const [isFocused, setIsFocused] = useState(false);

  const handleSubmit = (e) => {
    e.preventDefault();
    if (query.trim()) {
      onSearch(query.trim());
      setQuery('');
      setIsFocused(false);
    }
  };

  const popularSearches = ['headphones', 'laptop', 'fitness', 'smart home', 'gaming'];

  return (
    <div className="relative w-full max-w-2xl">
      <form onSubmit={handleSubmit}>
        <div className="relative">
          <Search className="absolute left-4 top-1/2 transform -translate-y-1/2 text-gray-400" size={20} />
          <input
            type="text"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            onFocus={() => setIsFocused(true)}
            placeholder="Search 50+ products... (headphones, laptop, fitness, etc.)"
            className="w-full pl-12 pr-12 py-4 bg-white/80 backdrop-blur-sm border border-gray-200 rounded-2xl focus:outline-none focus:ring-4 focus:ring-indigo-100 focus:border-indigo-300 text-gray-800 placeholder-gray-500 text-lg transition-all"
          />
          {query && (
            <button
              type="button"
              onClick={() => setQuery('')}
              className="absolute right-4 top-1/2 transform -translate-y-1/2 text-gray-400 hover:text-gray-600 transition-colors"
            >
              <X size={20} />
            </button>
          )}
        </div>
      </form>

      {/* Search Suggestions Dropdown */}
      {isFocused && (
        <div className="absolute top-full left-0 right-0 mt-2 bg-white/95 backdrop-blur-lg rounded-2xl shadow-2xl border border-gray-200 z-50 overflow-hidden">
          {/* Recent Searches */}
          {searchHistory.length > 0 && (
            <div className="p-4 border-b border-gray-100">
              <div className="flex items-center justify-between mb-3">
                <div className="flex items-center space-x-2 text-gray-600">
                  <Clock size={16} />
                  <span className="font-medium">Recent Searches</span>
                </div>
                <button
                  onClick={onClearHistory}
                  className="text-sm text-gray-500 hover:text-gray-700 transition-colors"
                >
                  Clear all
                </button>
              </div>
              <div className="flex flex-wrap gap-2">
                {searchHistory.slice(0, 5).map((term, index) => (
                  <button
                    key={index}
                    onClick={() => {
                      setQuery(term);
                      onSearch(term);
                      setIsFocused(false);
                    }}
                    className="bg-gray-100 hover:bg-gray-200 px-3 py-2 rounded-lg text-sm text-gray-700 transition-colors flex items-center space-x-1"
                  >
                    <Clock size={12} />
                    <span>{term}</span>
                  </button>
                ))}
              </div>
            </div>
          )}

          {/* Popular Searches */}
          <div className="p-4">
            <div className="flex items-center space-x-2 text-gray-600 mb-3">
              <TrendingUp size={16} />
              <span className="font-medium">Popular Now</span>
            </div>
            <div className="flex flex-wrap gap-2">
              {popularSearches.map((term, index) => (
                <button
                  key={index}
                  onClick={() => {
                    setQuery(term);
                    onSearch(term);
                    setIsFocused(false);
                  }}
                  className="bg-indigo-50 hover:bg-indigo-100 px-3 py-2 rounded-lg text-sm text-indigo-700 transition-colors"
                >
                  {term}
                </button>
              ))}
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default SearchBar;