import gspread
from google.oauth2.service_account import Credentials
from datetime import datetime

# الصلاحيات المطلوبة للوصول للشيت وDrive
SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

# المسار الكامل لملف JSON داخل مجلد المشروع
SERVICE_ACCOUNT_FILE = "/storage/emulated/0/Pydroid3/arabiatywain-main/service_account.json"

# اسم الشيت بالضبط
SHEET_NAME = "بلاغ السيارات"

# تسجيل الدخول باستخدام Service Account
creds = Credentials.from_service_account_file(SERVICE_ACCOUNT_FILE, scopes=SCOPES)
client = gspread.authorize(creds)

# فتح الشيت
sheet = client.open(SHEET_NAME).sheet1

# كتابة كلمة "تم الاتصال" في الخلية A1 بطريقة حديثة لتجنب التحذير
sheet.update(values=[["تم الاتصال"]], range_name="A1")

# طباعة التأكيد وأول صف
print("✅ الكود اشتغل والشيت اتفتح بنجاح!")
print("📄 أول صف:", sheet.row_values(1))