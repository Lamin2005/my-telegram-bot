
import os
from dotenv import load_dotenv

load_dotenv()

# Bot Configuration
BOT_TOKEN = os.getenv('BOT_TOKEN', 'YOUR_BOT_TOKEN_HERE')

# Payment Details - ငွေပေးချေမှုအချက်အလက်များ
KPAY_NUMBER = "09952177736"
KPAY_NAME = "La Min Hein"
WAVE_PAY_NUMBER = "09952177736"
WAVE_PAY_NAME = "La Min Hein"

# Class Information - သင်တန်းအချက်အလက်များ
CLASS_INFO = {
    "title": "🎯 AI Mastery Class - AI ကျွမ်းကျင်မှုသင်တန်း",
    "description": """
🤖 Welcome to our AI Mastery Class! / ကျွန်တော်တို့၏ AI သင်တန်းမှ ကြိုဆိုပါတယ်!

We teach cutting-edge AI technologies including: / ခေတ်မီ AI နည်းပညာများကို သင်ကြားပေးပါတယ်:

✨ **Vibe Coding** - Code with natural language / သဘာဝဘာသာစကားဖြင့် coding
🎨 **AI Prompts** - Master prompt engineering for images & videos / ပုံနှင့်ဗီဒီယိုများအတွက် prompt နည်းပညာ
🌐 **Website Building** - Create websites using free AI tools / အခမဲ့ AI tools များဖြင့် website development
🚀 **Hosting Services** - Deploy bots and websites / Bots နှင့် Websites များ online တင်ခြင်း

**What You'll Learn / သင်ယူရမည့်အရာများ:**
• Advanced prompt engineering techniques / အဆင့်မြင့် prompt နည်းပညာများ
• AI-powered web development / AI နည်းပညာဖြင့် web development
• Automated bot creation / အလိုအလျောက် bot များဖန်တီးခြင်း
• Free hosting solutions / အခမဲ့ hosting services
• Monetization strategies / ဝင်ငွေရှာနည်းများ

**Perfect for / မည်သူတွေအတွက်သင့်တော်ပါသလဲ:**
• Beginners wanting to learn AI / AI စတင်လေ့လာလိုသူများ
• Developers looking to upskill / Developer များ ကျွမ်းကျင်မှုတိုးတက်ရန်
• Entrepreneurs seeking automation / စီးပွားရေးလုပ်ငန်းရှင်များ
• Content creators / Content creator များ
""",
    "features": [
        "Live interactive sessions / တိုက်ရိုက်သင်ကြားမှုများ",
        "Hands-on projects / လက်တွေ့ project များ",
        "Lifetime access to materials / သင်ခန်းစာများ တစ်သက်တာကြည့်ရှုခွင့်",
        "Community support / Community အကူအညီ",
        "Certificate of completion / သင်တန်းပြီးဆုံးလက်မှတ်"
    ]
}

# About Us Information - ကျွန်ုပ်တို့အကြောင်း
ABOUT_US = """
🏢 **About Our Company / ကျွန်ုပ်တို့အကြောင်း**

We are passionate about democratizing AI education and making advanced technology accessible to everyone. / AI ပညာရပ်ကို လူတိုင်းလက်လှမ်းမီနိုင်အောင် ဆောင်ရွက်ပေးနေပါတယ်။

Our mission is to empower individuals and businesses with practical AI skills that can transform their careers and operations. / လူတိုင်း AI စွမ်းရည်များရရှိပြီး သူတို့၏အလုပ်အကိုင်နှင့်လုပ်ငန်းများတိုးတက်စေရန်။

**Our Vision / ကျွန်ုပ်တို့၏ မျှော်မှန်းချက်:**
To create a world where anyone can leverage AI technology regardless of their technical background. / နည်းပညာဗဟုသုတ်မရှိသူများပါ AI ကိုအသုံးချနိုင်သောကမ္ဘာတစ်ခုဖန်တီးရန်။

**Our Values / ကျွန်ုပ်တို့၏ တန်ဖိုးများ:**
• Innovation & Creativity / ဆန်းသစ်တီထွင်မှုနှင့် ဖန်တီးမှု
• Practical Learning / လက်တွေ့သင်ယူမှု
• Community Support / Community အကူအညီ
• Continuous Improvement / ဆက်လက်တိုးတက်မှု

**Why Choose Us? / ကျွန်ုပ်တို့ကို ဘာကြောင့်ရွေးချယ်သင့်သလဲ?**
✅ Industry-experienced instructors / အတွေ့အကြုံရှင် instructors များ
✅ Project-based learning / Project အခြေပြု သင်ယူမှု
✅ Affordable pricing / ဈေးနှုန်းချိုသာမှု
✅ Ongoing support / ဆက်လက်ပံ့ပိုးမှု
"""

# Contact Information - ဆက်သွယ်ရန်အချက်အလက်များ
CONTACT_INFO = """
📞 **Contact Us / ဆက်သွယ်ရန်**

We're here to help you! / သင့်ကိုကူညီရန် အဆင်သင့်ရှိပါတယ်!

Reach out to us through: / အောက်ပါနည်းလမ်းများဖြင့် ဆက်သွယ်နိုင်ပါတယ်:

**Email / အီးမေးလ်:** dioxidecarbondioxide@gmail.com
**Telegram / တယ်လီဂရမ်:** @laminhein1122
**Website / ဝက်ဘ်ဆိုဒ်:** https://laminhein-rbs8.vercel.app/

**Office Hours / ရုံးချိန်:**
Monday - Friday: 9:00 AM - 6:00 PM / တနင်္လာမှ သောကြာ - မနက် ၉ မှ ညနေ ၆ နာရီ
Saturday: 10:00 AM - 2:00 PM / စနေ - မနက် ၁၀ မှ နေ့လည် ၂ နာရီ

**Address / လိပ်စာ:**
LMH, Ayeyarwady Region / LMH၊ ဧရာဝတီတိုင်း
Pathein, Myanmar / ပုသိမ်မြို့၊ မြန်မာနိုင်ငံ

Feel free to message us with any questions about our classes, payment, or technical support! / သင်တန်း၊ ငွေပေးချေမှု သို့မဟုတ် နည်းပညာအကူအညီများအတွက် မေးမြန်းနိုင်ပါတယ်!
"""

# Help & FAQ - အကူအညီနှင့် မေးခွန်းများ
HELP_FAQ = """
❓ **Help & Frequently Asked Questions / အကူအညီနှင့် မေးခွန်းများ**

**General Questions / ယေဘုယျမေးခွန်းများ:**
Q: Who is this class for? / ဤသင်တန်းက မည်သူ့အတွက်နည်း?
A: Anyone interested in AI! No prior experience needed. / AI ကိုစိတ်ဝင်စားသူမည်သူမဆို! ကြိုတင်အတွေ့အကြုံမလိုအပ်ပါ။

Q: What do I need to get started? / စတင်ရန်ဘာလိုအပ်ပါသလဲ?
A: Just a computer and internet connection. / ကွန်ပျူတာနှင့် အင်တာနက်ချိတ်ဆက်မှုသာလိုအပ်ပါတယ်။

Q: Are the classes live or recorded? / သင်တန်းများက တိုက်ရိုက်လား ဗီဒီယိုဖမ်းထားတာလား?
A: We offer both live sessions and recorded materials. / တိုက်ရိုက်သင်ကြားမှုနှင့် ဗီဒီယိုသင်ခန်းစာနှစ်မျိုးလုံးရှိပါတယ်။

**Payment Questions / ငွေပေးချေမှုဆိုင်ရာမေးခွန်းများ:**
Q: What payment methods do you accept? / ငွေပေးချေမှုနည်းလမ်းဘယ်နှစ်မျိုးရှိပါသလဲ?
A: We accept KPay and WavePay. / KPay နှင့် WavePay နှစ်မျိုးလက်ခံပါတယ်။

Q: When will I get access after payment? / ငွေပေးချေပြီးဘယ်နှစ်ရက်အတွင်း ဝင်ရောက်နိုင်မလဲ?
A: Within 24 hours after payment confirmation. / ငွေပေးချေမှုအတည်ပြုပြီး ၂၄ နာရီအတွင်း။

Q: Is there a refund policy? / ငွေပြန်အမ်းခြင်းရှိပါသလား?
A: We offer refunds within 7 days if you're not satisfied. / မကျေနပ်ပါက ၇ ရက်အတွင်းငွေပြန်အမ်းပေးပါတယ်။

**Technical Questions / နည်းပညာဆိုင်ရာမေးခွန်းများ:**
Q: What if I miss a live class? / တိုက်ရိုက်သင်ခန်းစာလွတ်သွားရင်ဘာလုပ်ရမလဲ?
A: All sessions are recorded and available for replay. / သင်ခန်းစာအားလုံးကို ဗီဒီယိုဖမ်းထားပြီး နောက်မှကြည့်ရှုနိုင်ပါတယ်။

Q: Do I get certificate? / သင်တန်းပြီးလက်မှတ်ရမှာလား?
A: Yes, upon completion you'll receive a certificate. / ဟုတ်ကဲ့၊ သင်တန်းပြီးဆုံးပါက လက်မှတ်ချီးမြှင့်မည်။

**Need more help? / အခြားအကူအညီလိုအပ်ပါသလား?**
Contact us directly via the Contact section! / Contact section မှတစ်ဆင့် တိုက်ရိုက်ဆက်သွယ်ပါ!
"""
