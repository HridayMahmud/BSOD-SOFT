# Learning Notes — Phase 0 (Simple Bangla + English Terms)

## 1. Desktop, Website, Backend, Database
- **Desktop app:** Windows-এ install করে চালানো সফটওয়্যার।
- **Website/Portal:** Browser দিয়ে ব্যবহার করা অংশ; Customer ও Admin আলাদা access পাবে।
- **Backend/API:** Website ও desktop-এর request যাচাই করে business rules চালায়।
- **Database:** Account, license, order, activation ইত্যাদি তথ্য সংরক্ষণ করে।

## 2. MySQL বনাম SQLite
- **MySQL:** Server database; অনেক customer ও admin-এর shared central data রাখে।
- **SQLite:** Desktop app-এর local file database; local settings/cache রাখে।
- সহজ উদাহরণ: MySQL হলো অফিসের কেন্দ্রীয় রেকর্ড রুম; SQLite হলো নিজের কম্পিউটারের ব্যক্তিগত নোটবুক।

## 3. Authentication বনাম Authorization
- **Authentication:** তুমি কে—সেটি যাচাই (login)।
- **Authorization:** তুমি কী করতে পারবে—সেটি যাচাই (permission)।
- Login সফল হলেই কেউ Admin হয়ে যায় না; permission আলাদাভাবে পরীক্ষা করতে হয়।

## 4. License বনাম Activation
- **License:** ব্যবহার করার অধিকার।
- **Activation:** নির্দিষ্ট PC/device-এ সেই অধিকার চালু করার রেকর্ড।
- একটি license-এর default active device limit এক।

## 5. Offline lease
Server অনলাইনে license যাচাই করে সর্বোচ্চ ১৪ দিনের signed permission দেয়। Internet না থাকলেও app ওই সময় পর্যন্ত permission যাচাই করতে পারে। Lease শেষ হলে paid feature চালাতে আবার server authorization দরকার।

## 6. Digital signature
এটি sealed document-এর মতো। Server private key দিয়ে sign করে; desktop public key দিয়ে যাচাই করে। Public key দিয়ে signature verify করা যায়, কিন্তু private key বের করা যায় না। Private key desktop-এ রাখা যাবে না।

## 7. DPAPI
Windows-এর built-in data protection সুবিধা। Desktop-এর local refresh credential সুরক্ষিত রাখতে ব্যবহার করা যেতে পারে। এটি license signature-এর বিকল্প নয়।

## 8. Reverse proxy
Nginx সামনে দাঁড়িয়ে incoming web traffic গ্রহণ করে, তারপর Laravel/Next.js server-এ পাঠায়। এটি TLS termination, request limits ও routing-এ সাহায্য করে।

## 9. Phase 0 বনাম Phase 1
Phase 0-তে পরিকল্পনা, feasibility, risks ও documents যাচাই হয়। Phase 1-তে বাস্তব project foundation/code শুরু হবে। CTO review ও Owner approval ছাড়া Phase 1 শুরু হবে না।
