import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes
from config import *

# Set up logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send welcome message with main menu / ကြိုဆိုမှုစာတန်းနှင့် မူမီုနူးပေးမည်"""
    keyboard = [
        [InlineKeyboardButton("🎯 About Class", callback_data="about_class")],
        [InlineKeyboardButton("🏢 About Us", callback_data="about_us")],
        [InlineKeyboardButton("❓ Help & FAQ", callback_data="help_faq")],
        [InlineKeyboardButton("📞 Contact", callback_data="contact")],
        [InlineKeyboardButton("💳 Payments", callback_data="payments")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    welcome_text = """
🤖 **Welcome to AI Job Assistant Bot! / AI အလုပ်အကူ Bot မှ ကြိုဆိုပါတယ်!**

I'm here to help you learn AI technologies and manage your class information. / AI နည်းပညာများသင်ယူရန်နှင့် သင်တန်းအချက်အလက်များကို စီမံခန့်ခွဲရန် ကူညီပေးပါမယ်။

Please choose an option from the menu below: / အောက်ပါမီနူးမှ ရွေးချယ်ပါ:
    """
    
    await update.message.reply_text(
        welcome_text,
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )

async def handle_button_click(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle button clicks / ခလုတ်များနှိပ်ခြင်းကိုကိုင်တွယ်မည်"""
    query = update.callback_query
    await query.answer()
    
    callback_data = query.data
    
    if callback_data == "about_class":
        await show_about_class(query)
    elif callback_data == "about_us":
        await show_about_us(query)
    elif callback_data == "help_faq":
        await show_help_faq(query)
    elif callback_data == "contact":
        await show_contact(query)
    elif callback_data == "payments":
        await show_payments(query)
    elif callback_data == "back_to_main":
        await back_to_main_menu(query)

async def show_about_class(query):
    """Show class information / သင်တန်းအချက်အလက်များပြမည်"""
    text = f"""
{CLASS_INFO['title']}

{CLASS_INFO['description']}

**🎓 Course Features: / သင်တန်းအထူးခြားဆုံးများ:**
"""
    for feature in CLASS_INFO['features']:
        text += f"• {feature}\n"
    
    text += "\n**Ready to start your AI journey? / သင့် AI ခရီးစဉ်ကို စတင်�Readyလား?**\nUse the Payments section to enroll! / စာရင်းသွင်းရန် Payments ကဏ္ဍကိုသုံးပါ!"
    
    keyboard = [[InlineKeyboardButton("🔙 Back to Main Menu / မူမီုနူးသို့", callback_data="back_to_main")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text(
        text=text,
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )

async def show_about_us(query):
    """Show about us information / ကျွန်ုပ်တို့အကြောင်းပြမည်"""
    keyboard = [[InlineKeyboardButton("🔙 Back to Main Menu / မူမီုနူးသို့", callback_data="back_to_main")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text(
        text=ABOUT_US,
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )

async def show_help_faq(query):
    """Show help and FAQ / အကူအညီနှင့် မေးခွန်းများပြမည်"""
    keyboard = [[InlineKeyboardButton("🔙 Back to Main Menu / မူမီုနူးသို့", callback_data="back_to_main")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text(
        text=HELP_FAQ,
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )

async def show_contact(query):
    """Show contact information / ဆက်သွယ်ရန်အချက်အလက်များပြမည်"""
    keyboard = [[InlineKeyboardButton("🔙 Back to Main Menu / မူမီုနူးသို့", callback_data="back_to_main")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text(
        text=CONTACT_INFO,
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )

async def show_payments(query):
    """Show payment information / ငွေပေးချေမှုအချက်အလက်များပြမည်"""
    payment_text = f"""
💳 **Payment Information / ငွေပေးချေမှုအချက်အလက်**

We accept the following payment methods: / အောက်ပါငွေပေးချေမှုနည်းလမ်းများကိုလက်ခံပါတယ်:

**📱 KPay:**
• Phone Number: `{KPAY_NUMBER}`
• Account Name: {KPAY_NAME}

**🌊 Wave Pay:**
• Phone Number: `{WAVE_PAY_NUMBER}`
• Account Name: {WAVE_PAY_NAME}

**Payment Instructions: / ငွေပေးချေမှုညွှန်ကြားချက်များ:**
1. Send payment using one of the methods above / အထက်ပါနည်းလမ်းတစ်ခုခုသုံးပြီးငွေပေးချေပါ
2. Take a screenshot of the payment confirmation / ငွေပေးချေမှုအတည်ပြုချက် screenshot ရိုက်ပါ
3. Send the screenshot to @laminhein1122 / screenshot ကို @laminhein1122 သို့ပို့ပါ
4. You'll receive class access within 24 hours / ၂၄ နာရီအတွင်း သင်တန်းဝင်ရောက်ခွင့်ရမည်

**Class Fee: / သင်တန်းကြေး:** 50,000 MMK

**Important: / အရေးကြီး:**
• Include your Telegram username in payment note / ငွေပေးချေမှုမှတ်ချက်တွင် သင့် Telegram username ထည့်ပါ
• Keep payment confirmation safe / ငွေပေးချေမှုအတည်ပြုချက်ကိုသိမ်းဆည်းထားပါ
• Contact us if you don't receive access within 24 hours / ၂၄ နာရီအတွင်း ဝင်ရောက်ခွင့်မရပါက ဆက်သွယ်ပါ
"""
    
    keyboard = [[InlineKeyboardButton("🔙 Back to Main Menu / မူမီုနူးသို့", callback_data="back_to_main")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text(
        text=payment_text,
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )

async def back_to_main_menu(query):
    """Return to main menu / မူမီုနူးသို့ပြန်သွားမည်"""
    keyboard = [
        [InlineKeyboardButton("🎯 About Class", callback_data="about_class")],
        [InlineKeyboardButton("🏢 About Us", callback_data="about_us")],
        [InlineKeyboardButton("❓ Help & FAQ", callback_data="help_faq")],
        [InlineKeyboardButton("📞 Contact", callback_data="contact")],
        [InlineKeyboardButton("💳 Payments", callback_data="payments")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    welcome_text = """
🤖 **Welcome to AI Job Assistant Bot! / AI အလုပ်အကူ Bot မှ ကြိုဆိုပါတယ်!**

Please choose an option from the menu below: / အောက်ပါမီနူးမှ ရွေးချယ်ပါ:
    """
    
    await query.edit_message_text(
        welcome_text,
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send help message / အကူအညီမက်ဆေ့ချ်ပို့မည်"""
    help_text = """
**Available Commands: / ရနိုင်သော commands များ:**
/start - Start the bot and show main menu / Bot စပြီး မူမီုနူးပြမည်
/help - Show this help message / ဒီအကူအညီမက်ဆေ့ချ်ပြမည်

**Or use the interactive buttons to: / သို့မဟုတ် ခလုတ်များကိုသုံးပါ:**
• Learn about our AI classes / ကျွန်ုပ်တို့၏ AI သင်တန်းများအကြောင်းလေ့လာရန်
• Get to know us better / ကျွန်ုပ်တို့အကြောင်းပိုမိုသိရှိရန်
• Find answers to common questions / ဘုံမေးခွန်းများ၏အဖြေများရှာရန်
• Contact us directly / တိုက်ရိုက်ဆက်သွယ်ရန်
• Make payments / ငွေပေးချေရန်
"""
    await update.message.reply_text(help_text, parse_mode='Markdown')

def main() -> None:
    """Start the bot. / Bot ကိုစတင်မည်"""
    # Create Application
    application = Application.builder().token(BOT_TOKEN).build()

    # Add handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CallbackQueryHandler(handle_button_click))

    # Start the Bot / Bot ကိုစတင်မည်
    print("🤖 Bot is running... / Bot ကြ走走နေပါပြီ...")
    application.run_polling()

if __name__ == '__main__':
    main()
