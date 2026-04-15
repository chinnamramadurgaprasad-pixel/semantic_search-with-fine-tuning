# Semantic Search Engine (Django + MySQL + Fine-Tuning)

## 🚀 Features
- CRUD API for documents
- Semantic search using embeddings
- Fine-tuned embedding model
- MySQL storage
- Optional Celery async tasks

---

## 📁 Project Structure

backend/
    search/
        models.py
        views.py
        services/
        ml/

---

## ⚙️ Setup

### 1. Install dependencies
pip install -r requirements.txt

### 2. Setup MySQL
Update settings.py with DB credentials

### 3. Run migrations
python manage.py makemigrations
python manage.py migrate

### 4. Ingest data
python manage.py ingest_documents

### 5. Train model
python manage.py shell

from search.ml.train_embedding import train_model
train_model()

### 6. Run server
python manage.py runserver

---

## 🔍 API Endpoints

POST /api/documents/create/
GET /api/documents/
PUT /api/documents/<id>/update/
DELETE /api/documents/<id>/delete/
GET /api/search/?q=your_query

---

## 🧠 Fine-Tuning

Model is trained using SentenceTransformers and saved in:
search/ml/output_model/

---

## 📌 Future Improvements
- FAISS vector DB
- RAG (LLM answers)
- Docker deployment
