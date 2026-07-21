import os
from flask import Flask

# إعداد تطبيق الويب (الموقع)
app = Flask(__name__)

@app.route('/')
def home():
    return "مرحباً بك في موقع متجر الخصومات والبطاقات! البوت ويعمل بنجاح."

def main():
    # تشغيل السيرفر بالمنفذ المخصص من المنصة
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))

if __name__ == '__main__':
    main()
