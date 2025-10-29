# Blog_Appilcation
A secure, modular blog backend built with Flask, SQLAlchemy, JWT authentication, and MySQL.
Includes full CRUD for posts, categories, comments, and user profiles — with unit and integration tests using pytest.

# 1. Clone the Repository

  git clone https://github.com/safwan105/Blog_Appilcation.git
  cd Blog_Appilcation/backend

# 2.Install Requirements

  * Flask==3.0.0
  * Flask-SQLAlchemy==3.1.1
  * Flask-Bcrypt==1.0.1
  * Flask-JWT-Extended==4.6.0
  * Flask-CORS==4.0.0
  * PyMySQL==1.1.0
  * python-dotenv==1.0.0
  * cryptography==41.0.7
  * pytest
  * pytest-flask
  * Flask-Testing
  * pytest-cov==4.1.0

# 3.Update .env with your credentials:

  DATABASE_URL=mysql+pymysql://root:your_password@localhost/blog_db
  JWT_SECRET_KEY=your_jwt_secret
  SECRET_KEY=your_flask_secret

4.Running Tests:(All tests)
  pytest -v

# 5.Endpoints
  Method	Endpoint	Description
  POST	/api/auth/register	Register a new user
  POST	/api/auth/login	Login and get JWT token
  GET	/api/posts	List all posts
  POST	/api/posts	Create a post (JWT required)
  GET	/api/users/profile	Get user profile
  PUT	/api/users/profile	Update profile
  POST	/api/categories	Create category
  GET	/api/categories	List categories
  POST	/api/posts/<id>/comments	Add comment to post


# 🧱 Database Schema

  users: id, username, email, password, bio
  categories: id, name, slug, description
  posts: id, title, slug, content, excerpt, featured_image, status, user_id, category_id
  comments: id, content, user_id, post_id

# 🔐 Security Best Practices
  Secrets stored in .env (never committed)
  JWT-based authentication
  CSRF disabled for token-based auth
  CORS enabled for frontend integration

# 📦 Deployment
  git init
  git remote add origin https://github.com/safwan105/Blog_Appilcation.git
  git branch -M main
git push -u origin main
