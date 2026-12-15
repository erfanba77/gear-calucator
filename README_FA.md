# Bazelan Gear Calculator - Android project

این پوشه سورس اپلیکیشن اندروید است. پروژه با Kivy ساخته شده و منطق محاسبه را به صورت آفلاین اجرا می‌کند.

## امکانات
- ورودی تقسیمات نهایی و تعداد نخ
- ویرایش فهرست دنده‌های برنجی و دنده‌های موجود گیربکس
- انتخاب بازه جست‌وجوی دوم (از/تا)
- اول جست‌وجو در دنده‌های موجود؛ فقط اگر جواب صفر باشد، جست‌وجو در بازه انتخابی
- نمایش همه جواب‌ها به ترتیب ردیف
- کپی نتایج و ذخیره CSV در پوشه داده‌های برنامه

## ساخت APK
ساخت APK به Android SDK، Android NDK، Java و Buildozer نیاز دارد. این محیط ساخت اندروید را ندارد، بنابراین APK کامپایل‌شده را نمی‌توانم صادقانه به‌عنوان فایل آماده تحویل بدهم. سورس و تنظیمات ساخت آماده‌اند.

پیشنهاد می‌شود روی Ubuntu 22.04/24.04 یا WSL2 اجرا شود:

```bash
sudo apt update
sudo apt install -y python3-pip python3-venv git zip unzip openjdk-17-jdk \
  build-essential autoconf libtool pkg-config zlib1g-dev libncurses5-dev \
  libncursesw5-dev libtinfo5 cmake libffi-dev libssl-dev

python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip setuptools wheel
pip install buildozer cython==0.29.36

buildozer android debug
```

اولین بار دانلود Android SDK/NDK و وابستگی‌ها زمان‌بر است و اینترنت لازم دارد. خروجی معمولاً در پوشه `bin/` ساخته می‌شود.

برای ساخت نسخه انتشار امضاشده (release) باید کلید امضای اختصاصی ایجاد و تنظیم شود؛ فایل debug برای نصب و آزمایش روی گوشی مناسب است.

## نکته فارسی
رشته‌های فارسی در برنامه با `arabic-reshaper` و `python-bidi` برای شکل‌دهی و ترتیب راست‌به‌چپ آماده می‌شوند. فونت پیش‌فرض اندروید استفاده می‌شود.
