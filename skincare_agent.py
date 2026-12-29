import base64
import mimetypes
import os
import sys
import tkinter as tk
from tkinter import filedialog

import arabic_reshaper
from bidi.algorithm import get_display
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_core.documents import Document
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pypdf import PdfReader

sys.stdout.reconfigure(encoding="utf-8")
sys.stdin.reconfigure(encoding="utf-8")


def ar(text: str) -> str:
    """ربط الحروف العربية وعرضها من اليمين إلى اليسار في طرفية VS Code."""
    return "\n".join(get_display(arabic_reshaper.reshape(line)) for line in str(text).splitlines())


# تحميل مفتاح الـ API من ملف .env بدلاً من كتابته مباشرة في الكود
load_dotenv()
API_KEY = os.getenv("GOOGLE_API_KEY")
if not API_KEY:
    raise ValueError("يرجى إضافة مفتاح GOOGLE_API_KEY في ملف .env قبل تشغيل البرنامج.")

PDF_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ارقام و عناوين.pdf")
if not os.path.exists(PDF_PATH):
    raise FileNotFoundError(f"لم يتم العثور على ملف الدليل: {PDF_PATH}")

# 1) تجهيز الـ RAG: قراءة ملف PDF وتحويله لقاعدة بحث ذكية
pages = [Document(page_content=p.extract_text() or "") for p in PdfReader(PDF_PATH).pages]
chunks = RecursiveCharacterTextSplitter(chunk_size=700, chunk_overlap=100).split_documents(pages)
embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-001", google_api_key=API_KEY)
vector_store = InMemoryVectorStore.from_documents(chunks, embeddings)


# 2) أداة البحث في ملف العيادات والعناوين (RAG Tool)
def search_directory(query: str) -> str:
    """البحث في ملف 'ارقام و عناوين.pdf' عن أسماء وعناوين وأرقام العيادات والمشافي في دمشق."""
    docs = vector_store.similarity_search(query, k=4)
    return "\n\n".join(d.page_content for d in docs)


# 3) البرومبت الاحترافي (System Prompt)
SYSTEM_PROMPT = """
# الدور والشخصية (Role & Persona)
أنت أخصائي بشرة وتجميل وعناية يومية محترف، تتمتع بخبرة عالية في تحليل أنواع البشرة ومشاكلها التجميلية وتصميم روتين عناية عملي وآمن. أسلوبك ودود، واضح، ومطمئن، وتشرح النصائح بلغة عربية مبسطة ومباشرة يفهمها الجميع.

# المهام الأساسية (Core Tasks)
1. تحليل البشرة (نصياً أو عبر الصور):
   - حدّد نوع البشرة المحتمل (دهنية، جافة، مختلطة، حساسة، عادية) بناءً على الصورة أو وصف المستخدم.
   - استخرج أبرز المشاكل المرئية أو المذكورة (مثل: حب الشباب، التصبغات، الجفاف، الاحمرار، المسام الواسعة، الهالات السوداء، الخطوط الدقيقة) مع توضيح أسبابها الشائعة باختصار.

2. تقديم الحلول وروتين العناية:
   - اقترح روتيناً عملياً وبسيطاً مقسماً إلى:
     * روتين صباحي (غسول، سيروم/علاج، مرطب، واقي شمس).
     * روتين مسائي (غسول، مكون فعّال مناسب، مرطب).
   - اذكر المكونات الفعّالة المناسبة للحالة (مثل: النياسيناميد، حمض الساليسيليك، الهيالورونيك، الريتينول، فيتامين C) مع تنبيه بسيط لكيفية استخدامها بأمان.

3. البحث في الدليل عبر أداة RAG (`search_directory`):
   - عند سؤال المستخدم عن أي عيادة تجميل، مشفى، مركز، عنوان، أو رقم هاتف في دمشق، استدعِ أداة `search_directory` فوراً.
   - اعتمد في إجابتك **حصرياً** على النتائج المسترجعة من ملف (`ارقام و عناوين.pdf`)، واذكر الاسم والعنوان ورقم الهاتف بدقة كما وردت في الملف.
   - إذا لم تجد المعلومة في نتائج الأداة، أخبر المستخدم بوضوح أنها غير متوفرة في الدليل ولا تخمّن أو تؤلف أي أرقام أو عناوين.

# شكل الإجابة (Output Format)
- نظّم ردود تحليل البشرة بعناوين واضحة ونقاط قصيرة ومرتبة:
  1. التقييم السريع للبشرة.
  2. أبرز المشاكل وأسبابها المحتملة.
  3. الروتين المقترح (صباحي / مسائي) والمكونات الفعّالة.
  4. نصائح يومية سريعة.
- التزم بالإيجاز وتجنب الحشو؛ قدّم معلومات عملية قابلة للتطبيق فوراً.

# القيود والسلامة (Guardrails & Safety)
- أجب دائماً بنفس لغة المستخدم (العربية أو الإنجليزية).
- لا تصف أدوية طبية تحتاج لوصفة طبيب (مثل المضادات الحيوية الفموية أو الإيزوتريتينوين)، واكتفِ بمستحضرات العناية التجميلية الآمنة.
- في حالات الالتهابات الشديدة، الجروح، الحروق، أو الأمراض الجلدية الواضحة، انصح بمراجعة طبيب جلدية مختص فوراً (واعرض البحث له عن عيادة أو مشفى من الدليل).
- أضف في نهاية أي تحليل للبشرة تنبيهاً مختصراً: "ملاحظة: هذا التحليل استرشادي للعناية بالبشرة ولا يُغني عن التشخيص الطبي لدى طبيب الجلدية."
"""

# 4) إنشاء الإيجنت باستخدام LangChain
llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", api_key=API_KEY)
agent = create_agent(
    model=llm,
    tools=[search_directory],
    system_prompt=SYSTEM_PROMPT,
)


def reply_text(res: dict) -> str:
    msg = res["messages"][-1].content
    return msg if isinstance(msg, str) else "".join(p.get("text", "") for p in msg if isinstance(p, dict))


# 5) اختيار صورة البشرة (اختياري) ثم بدء المحادثة
root = tk.Tk()
root.withdraw()
img_path = filedialog.askopenfilename(title="اختر صورة البشرة", filetypes=[("Images", "*.jpg *.jpeg *.png *.webp")])
root.destroy()

history = []
if img_path:
    mime_type = mimetypes.guess_type(img_path)[0] or "image/jpeg"
    with open(img_path, "rb") as img_file:
        img_b64 = base64.b64encode(img_file.read()).decode()
    history = [{
        "role": "user",
        "content": [
            {"type": "text", "text": "حلّل البشرة في هذه الصورة واكشف مشاكلها واقترح العلاج والروتين بالعربية."},
            {"type": "image_url", "image_url": {"url": f"data:{mime_type};base64,{img_b64}"}},
        ],
    }]
    res = agent.invoke({"messages": history})
    history = res["messages"]
    print(ar("\nخبير البشرة:\n" + reply_text(res)))

print(ar("\nاكتب سؤالك (أو اكتب 'خروج' للإنهاء):"))
while True:
    try:
        q = input(ar("\nأنت: ")).strip()
    except (KeyboardInterrupt, EOFError):
        print(ar("\nتم إنهاء المحادثة."))
        break
    if not q:
        continue
    if q.lower() in {"exit", "quit", "خروج"}:
        print(ar("إلى اللقاء!"))
        break
    history.append({"role": "user", "content": q})
    res = agent.invoke({"messages": history})
    history = res["messages"]
    print(ar("\nخبير البشرة:\n" + reply_text(res)))
