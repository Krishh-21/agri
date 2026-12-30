#!/bin/bash
# Setup script for all features
# Run this after activating virtual environment

echo "🚀 Setting up Agricultural Income Optimization System..."
echo ""

echo "📦 Step 1: Initializing database..."
python scripts/init_db.py

echo ""
echo "📚 Step 2: Populating knowledge base..."
python scripts/populate_knowledge.py

echo ""
echo "✅ Setup complete!"
echo ""
echo "📝 Next steps:"
echo "1. Start backend: uvicorn app.main:app --reload --host 0.0.0.0 --port 8000"
echo "2. Register a user at http://localhost:8080/login.html"
echo "3. Populate forum: python scripts/populate_forum.py"
echo "4. Start frontend: cd ../web_app && python -m http.server 8080"
echo ""
echo "🎉 All features are ready!"

