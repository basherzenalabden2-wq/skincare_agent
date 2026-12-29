# Skincare AI Agent (وكيل ذكاء اصطناعي للعناية بالبشرة مع RAG)

مساعد ذكي للعناية بالبشرة مبني باستخدام **LangChain** ونماذج **Google Gemini**، يدعم تحليل صور البشرة، اقتراح روتين عناية صباحي ومسائي، والبحث الذكي (**PDF RAG**) في دليل العيادات والمشافي في دمشق.

> **An Arabic-first AI Skincare Specialist Agent** built with LangChain, Google Gemini (`gemini-3.5-flash-lite`), and in-memory PDF RAG for Damascus clinics & hospitals.

## المميزات (Features)

- **تحليل صور البشرة (Multimodal Vision):** إمكانية اختيار صورة للبشرة عبر نافذة `Tkinter` لتحليل نوع البشرة واستخراج المشاكل المحتملة.
- **روتين عناية مخصص:** اقتراح روتين صباحي ومسائي مع ذكر المكونات الفعّالة المناسبة وطريقة استخدامها بأمان.
- **بحث ذكي في ملف PDF (RAG):** استرجاع دقيق لأسماء وعناوين وأرقام العيادات والمشافي من ملف `ارقام و عناوين.pdf` عبر أداة `search_directory`.
- **دعم اللغة العربية في الطرفية:** تنسيق وعرض النصوص العربية بشكل سليم من اليمين إلى اليسار في طرفية VS Code باستخدام `arabic-reshaper` و `python-bidi`.
- **حماية مفتاح الـ API:** قراءة `GOOGLE_API_KEY` بأمان من ملف `.env`.

## التقنيات المستخدمة (Tech Stack)

- **Python 3.10+**
- **LangChain** (`langchain`, `langchain-core`, `langchain-google-genai`, `langchain-text-splitters`)
- **Google Gemini API** (`gemini-3.5-flash-lite` + `gemini-embedding-001`)
- **PyPDF** لقراءة واستخراج النصوص من ملف الـ PDF
- **python-dotenv** لإدارة متغيرات البيئة
- **Tkinter** لاختيار الصور من الجهاز

## هيكل المشروع (Project Structure)

```text
Skincare_AI_Agent/
├── skincare_agent.py      # الكود الرئيسي للإيجنت وأداة الـ RAG
├── ارقام و عناوين.pdf      # دليل العيادات والمشافي والمرافق في دمشق
├── requirements.txt       # المكتبات المطلوبة
├── .env.example           # نموذج لإعداد مفتاح API
├── .gitignore             # الملفات المستثناة من الرفع على GitHub
├── LICENSE                # رخصة المشروع (MIT)
└── README.md              # توثيق المشروع
```

## التثبيت والتشغيل (Setup & Usage)

### 1. استنساخ المشروع (Clone)
```bash
git clone https://github.com/<your-username>/Skincare_AI_Agent.git
cd Skincare_AI_Agent
```

### 2. إنشاء بيئة افتراضية وتثبيت المكتبات
```bash
python -m venv venv
# على ويندوز:
venv\Scripts\activate
# على لينكس / ماك:
source venv/bin/activate

pip install -r requirements.txt
```

### 3. إعداد مفتاح Google API
انسخ ملف `.env.example` إلى `.env` وضع مفتاحك من [Google AI Studio](https://aistudio.google.com/apikey):

```bash
cp .env.example .env
```

ثم عدّل ملف `.env`:
```env
GOOGLE_API_KEY=your_actual_api_key_here
```

### 4. تشغيل الوكيل
```bash
python skincare_agent.py
```

- ستظهر نافذة لاختيار صورة للبشرة (يمكنك إغلاقها للمتابعة بالمحادثة النصية فقط).
- اكتب سؤالك في الطرفية، ولإنهاء المحادثة اكتب `خروج` أو `exit`.

## تنبيه طبي (Disclaimer)

هذا المشروع مخصص للأغراض التعليمية والاسترشادية في العناية اليومية بالبشرة فقط، ولا يُغني بأي حال من الأحوال عن الاستشارة أو التشخيص الطبي لدى طبيب جلدية مختص.

## الرخصة (License)

هذا المشروع مرخّص بموجب رخصة [MIT](LICENSE).
