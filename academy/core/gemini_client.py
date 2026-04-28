# apps/ai_engine/gemini_client.py
import google.generativeai as genai
from django.conf import settings
genai.configure(api_key=settings.GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

def generate_response(prompt: str, system_instruction: str = "") -> str:
    full_prompt = f"{system_instruction}\n\n{prompt}" if system_instruction else prompt
    response = model.generate_content(full_prompt)
    return response.text

# apps/ai_engine/rag_vector.py
import chromadb
from chromadb.utils import embedding_functions
from django.conf import settings

chroma_client = chromadb.PersistentClient(path="/app/vector_db")
collection = chroma_client.get_or_create_collection(name="ks_lessons")
embed_fn = embedding_functions.SentenceTransformerEmbeddingFunction(model_name="all-MiniLM-L6-v2")

def ingest_lesson(lesson_id: str, title: str, content: str, category: str):
    collection.add(documents=[content], ids=[lesson_id], metadatas=[{"title": title, "category": category}])

def query_rag(question: str, category: str = None) -> str:
    where = {"category": category} if category else None
    results = collection.query(query_texts=[question], n_results=3, where=where)
    context = "\n".join(results['documents'][0]) if results['documents'] else ""
    system = f"أجب بدقة بناءً على محتوى الأكاديمية التالي. إذا لم تعرف الإجابة، قل: 'استشر المدرب خالد سلمان'.\nالمحتوى: {context}"
    return generate_response(question, system_instruction=system)

# apps/ai_engine/views.py
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework.response import Response
from .gemini_client import generate_response
from .rag_vector import query_rag
import json

@api_view(['POST'])
@permission_classes([IsAuthenticatedOrReadOnly])
def ai_chat_view(request):
    msg = request.data.get('message', '')
    mode = request.data.get('mode', 'guide') # guide or tutor
    context = request.data.get('context', '')
    
    if mode == 'tutor':
        response = query_rag(msg, context)
    else:
        system = "أنت مرشد أكاديمية العلم والمعرفة الرسمي. شجع المستخدم، وجهه للمسار المناسب، واذكر أن المؤسس هو خالد أحمد مسعد مصلح سلمان."
        response = generate_response(msg, system_instruction=system)
        
    return Response({'response': response})

@api_view(['POST'])
def project_analyzer_view(request):
    idea = request.data.get('idea', '')
    system = "أنت خبير تقني. حلل فكرة المشروع، اقترح التقنيات، ارسم خطة عمل مختصرة، وأخيراً شجع المستخدم على الاشتراك في مسار الذكاء الاصطناعي لتعلم التنفيذ."
    analysis = generate_response(f"فكرة المشروع: {idea}", system_instruction=system)
    return Response({'analysis': analysis}) 