import React from "react";
import { Heart, Star, ShoppingCart } from "lucide-react";

const ProductCard = ({ product, onAddToCart, onViewDetails }) => {
  return (
    <div className="bg-white rounded-2xl shadow-lg hover:shadow-2xl transition-all p-4">
      
      {/* Product Image with Error Handling */}
      <div className="w-full h-48 rounded-xl overflow-hidden bg-gray-200">
        <img
          src={product.image}
          alt={product.name}
          className="w-full h-full object-cover"
          onError={(e) => {
            e.target.src = "https://via.placeholder.com/400x300?text=No+Image";
            e.target.className = "w-full h-full object-contain p-4";
          }}
        />
      </div>

      {/* Product Info */}
      <div className="mt-4">
        <div className="flex justify-between items-center">
          <span className="text-sm bg-purple-100 text-purple-700 px-3 py-1 rounded-full">
            {product.category}
          </span>

          <div className="flex items-center gap-1">
            <Star size={16} className="text-yellow-500" />
            <span className="text-sm font-semibold">{product.rating}</span>
          </div>
        </div>

        <h3 className="text-lg font-bold text-gray-900 mt-2">
          {product.name}
        </h3>

        <p className="text-sm text-gray-600 mt-1 line-clamp-2">
          {product.description}
        </p>

        <div className="flex justify-between items-center mt-4">
          <span className="text-2xl font-bold text-gray-900">
            ₹{Number(product.price).toLocaleString("en-IN")}
          </span>
          <span className="text-green-600 text-sm font-medium">In Stock</span>
        </div>

        <div className="flex justify-between items-center mt-4">
          <button
            onClick={() => onAddToCart(product)}
            className="flex items-center gap-2 bg-purple-600 text-white px-4 py-2 rounded-xl hover:bg-purple-700 transition-all"
          >
            <ShoppingCart size={18} /> Add to Cart
          </button>

          <button
            onClick={() => onViewDetails(product)}
            className="p-3 rounded-full bg-gray-100 hover:bg-gray-200 transition-all"
          >
            <Heart size={20} className="text-gray-600 hover:text-red-500" />
          </button>
        </div>
      </div>
    </div>
  );
};

export default ProductCard;