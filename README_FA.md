# Bazelan Gear Calculator - Android project

این پوشه سورس اپلیکیشن اندروید است. پروژه با Kivy ساخته شده و منطق محاسبه را به صورت آفلاین اجرا می‌کند.

## امکانات
- ورودی تقسیمات نهایی و تعداد نخ
- ویرایش فهرست دنده‌های برنجی و دنده‌های موجود گیربکس
- انتخاب بازه جست‌وجوی دوم (از/تا)
- اول جست‌وجو در دنده‌های موجود؛ فقط اگر جواب صفر باشد، جست‌وجو در بازه انتخابی
- نمایش همه جواب‌ها به ترتیب ردیف
- کپی نتایج و ذخیره CSV در پوشه داده‌های برنامه

## دریافت فایل APK
با هر push به شاخه `main`، GitHub Actions فایل APK آزمایشی (debug) را می‌سازد. برای ساخت دستی نیز از زبانه **Actions** گردش‌کار **Build Android APK** را انتخاب و **Run workflow** را اجرا کنید. پس از موفقیت، در صفحه اجرای گردش‌کار، artifact با نام `bazelan-gear-calculator-apk` را از بخش **Artifacts** دانلود کنید. artifact پس از ۱۴ روز منقضی می‌شود.

## ساخت APK به‌صورت محلی
ساخت APK به Android SDK، Android NDK، Java و Buildozer نیاز دارد. روی Ubuntu 22.04/24.04 یا WSL2 اجرا شود:

```bash
sudo apt update
sudo apt install -y python3-pip python3-venv git zip unzip curl openjdk-17-jdk \
  build-essential autoconf libtool pkg-config zlib1g-dev libncurses5-dev \
  libncursesw5-dev libtinfo5 cmake libffi-dev libssl-dev

python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip setuptools wheel
pip install buildozer cython==0.29.36

SDK_ROOT="$HOME/.buildozer/android/platform/android-sdk"
mkdir -p "$SDK_ROOT"
curl -fsSL https://dl.google.com/android/repository/commandlinetools-linux-11076708_latest.zip -o /tmp/android-commandline-tools.zip
unzip -q /tmp/android-commandline-tools.zip -d "$SDK_ROOT"
mv "$SDK_ROOT/cmdline-tools" "$SDK_ROOT/tools"
yes | "$SDK_ROOT/tools/bin/sdkmanager" --sdk_root="$SDK_ROOT" --licenses
yes | "$SDK_ROOT/tools/bin/sdkmanager" --sdk_root="$SDK_ROOT" \
  "platform-tools" "build-tools;36.0.0" "platforms;android-35"

buildozer android debug
```

اولین بار دانلود Android SDK/NDK و وابستگی‌ها زمان‌بر است و اینترنت لازم دارد. خروجی معمولاً در پوشه `bin/` ساخته می‌شود.

برای ساخت نسخه انتشار امضاشده (release) باید کلید امضای اختصاصی ایجاد و تنظیم شود؛ فایل debug برای نصب و آزمایش روی گوشی مناسب است.

## نکته فارسی
رشته‌های فارسی در برنامه با `arabic-reshaper` و `python-bidi` برای شکل‌دهی و ترتیب راست‌به‌چپ آماده می‌شوند. فونت Vazirmatn همراه برنامه بسته‌بندی شده تا نمایش حروف فارسی به فونت نصب‌شده روی گوشی وابسته نباشد.
