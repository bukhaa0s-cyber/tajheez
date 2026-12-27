# تجهيز الشقق

تطبيق تنظيف وتجهيز الشقق اليومية: https://bukhaa0s-cyber.github.io/tajheez/

ينحفظ على شاشة الجوال (آيفون وأندرويد) بدون متجر.

## كيف يشتغل
- **الواجهة** `public/`: تنشر لحالها على GitHub Pages بعد ما تنجح الاختبارات.
- **البيانات**: مشروع Firebase مستقل `tajheez-f5075` (Firestore في الدمام). القواعد في `firestore.rules` تنلصق في Firestore ← Rules بعد كل تعديل عليها.
- **الدخول**: Gmail، أو رقم جوال ورمز من 6 أرقام.
- **`worker/`** على Cloudflare (مجاني): إشعارات الجوال، نسخ حجوزات قِسمة كل 5 دقائق (الشقة والتاريخ والمنصة فقط، بدون أسعار ولا أسماء ضيوف)، تذكير الخروج، ومسح الصور بعد 90 يوم والإشعارات بعد 12 ساعة، وترجمة الرسائل بذكاء Cloudflare (ضمن 10,000 Neurons مجانية يومياً).

## إعداد `worker/` مرة وحدة
1. Cloudflare ← `tajheez-push` ← Edit code: الصق `worker/worker.js` وانشر. ثم Settings ← Bindings ← أضف Workers AI باسم `AI`. الجدولة: `*/5 * * * *` و `0 1 * * *`.
2. Secret باسم `SERVICE_ACCOUNT` فيه ملف حساب الخدمة من مشروع tajheez كامل. **سري، ما ينكتب هنا.**
3. في Google Cloud لمشروع قِسمة: بريد حساب الخدمة ياخذ دور `Cloud Datastore Viewer` (قراءة فقط).
4. عنوان الـ Worker ينكتب في `PUSH_URL` في `public/config.js`.

## الاختبارات
- `npm test`: قواعد الحماية على محاكي Firestore.
- `npm run test:worker`: الإشعارات وحجوزات قِسمة والتذكير ومسح الصور.
- `python3 test/client/walk.py`: التطبيق كامل بعدة أجهزة على خلفية بديلة.

`public/index.html` ينبني من `tools/demo.html` بأمر `python3 tools/build.py`.
