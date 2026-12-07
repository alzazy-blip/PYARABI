import os, glob
from google.colab import files

# 1. ربط مجلد /content/sdk بالمسار الافتراضي الذي يبحث فيه Buildozer
os.makedirs("/root/.buildozer/android/platform", exist_ok=True)
!rm -rf /root/.buildozer/android/platform/android-sdk /root/.buildozer/android/platform/android-ndk-r25b
!ln -s /content/sdk /root/.buildozer/android/platform/android-sdk
!ln -s /content/sdk/ndk/25.1.8937393 /root/.buildozer/android/platform/android-ndk-r25b

# 2. تفعيل Java 17 وأداة aidl
os.environ["JAVA_HOME"] = "/usr/lib/jvm/java-17-openjdk-amd64"
os.environ["PATH"] = "/content/sdk/build-tools/33.0.2:" + os.environ["PATH"]

# 3. تنظيف buildozer.spec من السطور الزائدة في آخر الملف وتشغيل البناء
os.chdir("/content/PYARABI")
!git checkout -- buildozer.spec
!yes | buildozer -v android debug

# 4. تحميل الـ APK فور انتهائه
apks = glob.glob("/content/PYARABI/bin/*.apk")
if apks:
    print("SUCCESS! APK Ready:", apks[0])
    files.download(apks[0])
