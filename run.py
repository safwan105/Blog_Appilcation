from app import create_app

app = create_app()

if __name__ == '__main__':
    print("🚀 Starting Flask Blog API...")
    print("📡 Server running at: http://localhost:5000")
    print("📚 API Documentation:")
    print("   - POST /api/auth/register")
    print("   - POST /api/auth/login")
    print("   - GET  /api/posts")
    print("   - POST /api/posts (protected)")
    app.run(debug=True, host='0.0.0.0', port=5000)