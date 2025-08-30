from flask import Flask
import threading

app = Flask('')

@app.route('/')
def home():
    return "البوت شغال 24/7"

def run_web():
    app.run(host='0.0.0.0', port=8080)

threading.Thread(target=run_web).start()
import os
import importlib.util
import telebot
import re 
import random
import requests
import urllib.parse
from telebot import types
import threading

def install_if_missing(package, pip_name=None):
    if pip_name is None:
        pip_name = package
    spec = importlib.util.find_spec(package)
    if spec is None:
        print(f"📦 جاري تثبيت: {pip_name}")
        os.system(f"pip install {pip_name}")
    else:
        print(f"✅ {package} مثبت بالفعل")

install_if_missing("telebot", "pyTelegramBotAPI")


FACTORY_TOKEN = '7416768678:AAE37fv43fDnfXdfCnvoY6V3yoFmKD9Y5tU'
owner = '8008961376'
owner_2 = '8008961376'
ADMINS =[owner, owner_2]
factory_bot = telebot.TeleBot(FACTORY_TOKEN)

bots_data = {}

def run_created_protection_bot(bot_token):
    bot = telebot.TeleBot(bot_token)

    @bot.message_handler(commands=['start'])
    def start(message):
        user_id = message.from_user.id
        chat_id = message.chat.id
        bot_data = bots_data.get(bot_token)

        if not bot_data:
            bot.send_message(chat_id, "⚠️ لم يتم العثور على بيانات هذا البوت.")
            return

        if user_id == bot_data["owner_id"]:
            if bot_data["channel"] is None:
                bot.send_message(chat_id, "🔗 أرسل معرف قناتك (بدون @) لتعيينها كقناة اشتراك إجباري.")
                return
            
        else:
            if bot_data["channel"]:
                channel_username = bot_data["channel"]
                try:
                    member = bot.get_chat_member('@' + channel_username, user_id).status
                    if member not in ["member", "administrator", "creator"]:
                        markup = types.InlineKeyboardMarkup()
                        btn_sub = types.InlineKeyboardButton("📢 اشترك هنا", url=f"https://t.me/{channel_username}")
                        markup.add(btn_sub)
                        bot.send_message(chat_id, "⚠️ يجب أن تشترك في القناة أولاً:", reply_markup=markup)
                        return
                except Exception as e:
                    bot.send_message(chat_id, f"⚠️ خطأ أثناء التحقق من الاشتراك: {e}")
                    return

        bot_name = bot.get_me().username
        channel_username = bot_data["channel"] if bot_data["channel"] else "no_channel"
        owner_id = bot_data["owner_id"]

        markup = types.InlineKeyboardMarkup()
        owner_user_button = types.InlineKeyboardButton("المطور", url=f"tg://user?id={owner_id}")
        button_channel = types.InlineKeyboardButton("📢 القناه", url=f"https://t.me/{channel_username}")
        add_to_group_button = types.InlineKeyboardButton("➕ اضافه الي مجموعتي", url=f"https://t.me/{bot_name}?startgroup")
        add__button = types.InlineKeyboardButton('🍂 شرح الاستخدام 🍂', callback_data = 'callback' )

        markup.add(owner_user_button, add__button)
        markup.add(button_channel, add_to_group_button)

        bot.send_photo(
            chat_id,
            photo='https://b.top4top.io/p_3522hydbs1.jpg',
            caption="""ـــــــــــــــــــــــــــــــــــــــــــــــــــــــــ
🎤╖ أهلآ بك عزيزي أنا بوت حمايه جروبات
⚙️╢ وظيفتي حماية المجموعات
✅╢ لتفعيل البوت عليك اتباع مايلي 
🔘╢ أضِف البوت إلى مجموعتك
⚡️╢ ارفعهُ » مشرف
⬆️╜ سيتم ترقيتك مالك في البوت
ـــــــــــــــــــــــــــــــــــــــــــــــــــــــــ""",
            reply_markup=markup,
            reply_to_message_id=message.message_id
        )

    @bot.message_handler(commands=['admin'])
    def pro(message):
        
        if message.chat.type not in ["group", "supergroup"]:
            bot.reply_to(message, "⚠️ هذا الأمر يعمل فقط داخل المجموعات.")
            return

        member = bot.get_chat_member(message.chat.id, message.from_user.id)
        if member.status in ["administrator", "creator"]:
            if message.reply_to_message:
                user = message.reply_to_message.from_user.id
                userN = message.reply_to_message.from_user.first_name

                try:
                    bot.promote_chat_member(
                        message.chat.id,
                        user,
                        can_manage_chat=True,
                        can_delete_messages=True,
                        can_manage_video_chats=True,
                        can_restrict_members=True,
                        can_promote_members=False
                    )
                    bot.send_message(
                        chat_id=message.chat.id,
                        text=f'✅ تمت ترقية {userN} إلى مشرف',
                        reply_to_message_id=message.message_id
                    )
                except Exception as e:
                    bot.reply_to(message, f"⚠️ خطأ: {e}")
            else:
                bot.reply_to(message, "⚠️ يجب أن ترد على رسالة الشخص الذي تريد ترقيته.")
        else:
            bot.reply_to(message, "🚫 أنت لست مشرفًا وليس لديك هذه الصلاحية.")
    @bot.message_handler(func=lambda m: m.chat.type == "private" and m.from_user.id ==bots_data[bot_token]["owner_id"] and bots_data[bot_token]["channel"] is None)
    def save_channel(message):
    	channel_username = message.text.strip().replace("@", "")
    	bots_data[bot_token]["channel"] = channel_username
    	bot.send_message(message.chat.id, f"✅ تم حفظ القناة: @{channel_username}")

    @bot.callback_query_handler(func=lambda call: call.data =="callback")
    def hello(call):
    	bot.send_message(call.message.chat.id, '''✦━──『 شرح بوت الحماية』──━✦

⚙️ الاستخدام العام:

  تطوير مستمر وإدارة كاملة للمجموعات. ⟿

 ✦━━『 أوامر الإدارة 』━━✦
 
لعرض الاوامر ارسل كلمة.   ( اوامر.. الاوامر )» ♡★

🍃 حذف [عدد] — حذف عدد من الرسائل  
‼️ كتم — رد على العضو لكتمه  
🩶 إلغاء كتم — رد لإلغاء كتم عضو  
💢 حظر / إلغاء حظر — لحظر أو فك الحظر  
🎫 تثبيت / إلغاء تثبيت — لتثبيت أو إلغاء تثبيت  
✨ ترقية، رفع مشرف، رفع ادمن / تنزيل — لترقية أو تنزيل مشرف  
💀 كشف — معلومات عن عضو  
🍂 ايدي — عرض معرف العضو

✦ استمتع ببوت الحمايه  — التكامل والجمال في بوت واحد!''')
    @bot.message_handler(content_types=['new_chat_members'])
    def new_user(message):
    	for new in message.new_chat_members:
    		user_id = new.id
    		first_name = new.first_name
    		bot.send_message(chat_id=message.chat.id,text=f'''نورتنا يا <a href="tg://user?id={user_id}"> {first_name} </a> 🤍❬ ممنوع الالفاظ والبرايفت واللينكات ❭ ⚠️❬ غير كدة كلنا اخوات واصحاب ❭ ❤️ √''',reply_to_message_id=message.message_id,parse_mode='HTML')
    @bot.message_handler(func=lambda message : message.text and message.text.lower()=='حظر')
    def kick_member(message):
    	if message.chat.type not in ["group", "supergroup"]:
    		bot.reply_to(message, '⚠️ هذا الأمر مخصص فقط للجروبات ')
    		return
    	member = bot.get_chat_member(message.chat.id, message.from_user.id)
    	if member.status not in ["administrator", "creator"]:
    		bot.reply_to(message, '🚫 أنت لست أدمن وليس لديك صلاحية الحظر.')
    		
    	if not message.reply_to_message:
    		bot.reply_to(message, "⚠️ يجب أن ترد على رسالة العضو الذي تريد طرده بكلمة (حظر).")
    		return
    	try:
    		user_id = message.reply_to_message.from_user.id
    		user_name = message.reply_to_message.from_user.first_name
    		bot.kick_chat_member(message.chat.id, user_id)
    		bot.send_message(message.chat.id, f'✅ تم حظر العضو [{user_name}](tg://user?id={user_id}) بنجاح.', parse_mode="Markdown")
    	except Exception as e:
    		bot.reply_to(message, f"⚠️ حدث خطأ أثناء محاولة الحظر:\n{e}")
    @bot.message_handler(func=lambda message: message.text and message.text.lower() in ['فك حظر', 'فك الحظر', 'إلغاء الحظر'])
    def unban(message):
    	try:
    		if not message.reply_to_message:
    			bot.reply_to(message, '⚠️ يرجى الرد على رسالة العضو الذي تريد فك حظره.')
    			return
    		admin = bot.get_chat_member(message.chat.id, message.from_user.id)
    		if admin.status not in ["administrator", "creator"]:
    			bot.reply_to(message, "🚫 الأمر للمشرفين فقط.")
    			return
    		bot_info = bot.get_me()
    		bot_member = bot.get_chat_member(message.chat.id, bot_info.id)
    		if bot_member.status != "administrator":
    			bot.reply_to(message, "❗ لا أستطيع تنفيذ الأمر لأنني لست مشرفًا.")
    			return
    		if not bot_member.can_restrict_members:
    			bot.reply_to(message, "⚠️ ليس لدي صلاحية فك الحظر. يرجى تفعيلها لي.")
    			return
    		target_user_id = message.reply_to_message.from_user.id
    		bot.unban_chat_member(message.chat.id, target_user_id)
    		bot.send_message(message.chat.id, f"✅ تم فك حظر العضو [{message.reply_to_message.from_user.first_name}](tg://user?id={target_user_id}) بنجاح.", parse_mode="Markdown")
    	except Exception as e:
    		bot.reply_to(message, f"❌ خطأ: {str(e)}")
    @bot.message_handler(func=lambda message: message.text and message.text.lower()=='تنزيل')
    def unadmin(message):
    	if message.chat.type not in ["group", "supergroup"]:
    		bot.reply_to(message, '⚠️ هذا الأمر مخصص فقط للجروبات ')
    		return
    	member = bot.get_chat_member(message.chat.id, message.from_user.id)
    	if member.status not in ["administrator", "creator"]:
    		bot.reply_to(message, 'انت لست ادمن وليس لديك هذه الصلاحية ⚠️')
    		return
    	if not message.reply_to_message:
    		bot.reply_to(message, 'يجب الرد علي الشخص الذي تريد ازاله من الاشراف بكلمه (تنزيل)')
    	try:
    		reuser = message.reply_to_message.from_user
    		user = message.from_user
    		user_id = reuser.id
    		user_name = reuser.first_name
    		userid = user.id
    		user_first_name = user.first_name
    		bot.promote_chat_member(message.chat.id, user_id,can_manage_chat=False,can_delete_messages=False,can_manage_video_chats=False,can_restrict_members=False,can_promote_members=False)
    		bot.send_message(message.chat.id, f' تم إزاله [{user_name}](tg://user?id={user_id})من الاشراف بنجاح من قبل [{user_first_name}](tg://user?id={userid})✨', parse_mode  = 'Markdown')
    	except  Exception as e:
    		bot.reply_to(message, f'حدث خطا {e}')
    @bot.message_handler(func=lambda message: message.text and message.text.lower()=='كتم')
    def bann(message):
    	if message.chat.type not in ["group", "supergroup"]:
    		bot.reply_to(message, '⚠️ هذا الأمر مخصص فقط للجروبات ')
    		return
    	member = bot.get_chat_member(message.chat.id, message.from_user.id)
    	if member.status not in ["administrator", "creator"]:
    		bot.reply_to(message, 'انت لست ادمن وليس لديك هذه الصلاحية ⚠️')
    		return
    	reuser = message.reply_to_message.from_user
    	user_name = reuser.first_name
    	user = message.from_user.id
    	user_first_name = message.from_user.first_name
    	user_id = reuser.id
    	bot.restrict_chat_member(message.chat.id, user_id, permissions=types.ChatPermissions(can_send_messages=False, can_send_media_messages=False,can_send_polls=False,can_send_other_messages=False,can_add_web_page_previews=False,can_change_info=False,can_invite_users=False,can_pin_messages=False))
    	bot.send_message(message.chat.id, f'تم كتم [{user_name}](tg://user?id={user_id}) بنجاح من قبل [{user_first_name}](tg://user?id={user})✨', parse_mode  = 'Markdown')

    
    @bot.message_handler(func=lambda message: message.text and message.text.lower() in ['رفع ادمن','رفع مشرف'])
    def pro(message):
    	if message.chat.type not in ["group", "supergroup"]:
    		bot.reply_to(message, '⚠️ هذا الأمر مخصص فقط للجروبات ')
    		return
    	member = bot.get_chat_member(message.chat.id, message.from_user.id)
    	if member.status not in ["administrator", "creator"]:
    		bot.reply_to(message, 'انت لست ادمن وليس لديك هذه الصلاحية ⚠️')
    		return
    	
    	if not message.reply_to_message:
    		bot.reply_to(message, 'يجب الرد علي الشخص الذي تريد رفعه مشرف بكلمه (رفع مشرف ، رفع ادمن)')
    	try:
    		user_id = message.reply_to_message.from_user.id
    		user_name = message.reply_to_message.from_user.first_name
    		userid = message.from_user.id
    		user_first_name = message.from_user.first_name
    		bot.promote_chat_member(message.chat.id, user_id,can_manage_chat=True,can_delete_messages=True,can_manage_video_chats=True,can_restrict_members=True,can_promote_members=False)
    		bot.send_message(message.chat.id, f'تم رفع [{user_name}](tg://user?id={user_id})مشرف بنجاح من قبل [{user_first_name}](tg://user?id={userid})✨', parse_mode  = 'Markdown')
    	except  Exception as e:
    		bot.reply_to(message, f'حدث خطا {e}')
    	
    @bot.message_handler(func=lambda message: message.text and message.text.lower() in ['إلغاء الكتم','الغاء الكتم'])
    def unban(message):
    	if message.chat.type not in ["group", "supergroup"]:
    		bot.reply_to(message, '⚠️ هذا الأمر مخصص فقط للجروبات ')
    		return
    	member = bot.get_chat_member(message.chat.id, message.from_user.id)
    	if member.status not in ["administrator", "creator"]:
    		bot.reply_to(message, 'انت لست ادمن وليس لديك هذه الصلاحية ⚠️')
    		return
    	reuser = message.reply_to_message.from_user
    	user_name = reuser.first_name
    	user = message.from_user.id
    	user_first_name = message.from_user.first_name
    	user_id = reuser.id
    	bot.restrict_chat_member(message.chat.id, user_id, permissions=types.ChatPermissions(can_send_messages=True, can_send_media_messages=True,can_send_polls=True,can_send_other_messages=True,can_add_web_page_previews=True,can_change_info=True,can_invite_users=True,can_pin_messages=True))
    	bot.send_message(message.chat.id, f'تم فك كتم [{user_name}](tg://user?id={user_id}) بنجاح من قبل [{user_first_name}](tg://user?id={user})✨', parse_mode  = 'Markdown')
    
    @bot.message_handler(func=lambda message: message.text and message.text.lower() in ['كشف'])
    def kash(message):
    	user = message.reply_to_message.from_user
    	member = bot.get_chat_member(message.chat.id, user.id)
    	status = member.status
    	admin = {"creator": "مالك الجروب","administrator": "مشرف", "member": "عضو","restricted": "مقيّد", "left": "غادر", "kicked": "مطـرود"}.get(status, "غير معروف")
    	fullname = user.full_name
    	username = user.username or "لا يوجد"
    	user_id = user.id
    	your_photo = bot.get_user_profile_photos(user.id)
    	if your_photo.total_count > 0:
    		bot.send_photo(message.chat.id, photo=your_photo.photos[0][0].file_id, caption= f"""
◍ الاسم »  {fullname}
◍ الايدي »  {user_id}
◍ المعرف »  @{username}
◍ الرتبه »  {admin}
◍ نوع الكشف »  كشف بالرد
◍ سعر الكشف »  
ههه بهزر معاك من غير فلوس طبعاً ❤️😂
""")
    	else:
    		bot.send_message(message.chat.id, text= f"""
◍ الاسم »  {fullname}
◍ الايدي »  {user_id}
◍ المعرف »  @{username}
◍ الرتبه »  {admin}
◍ نوع الكشف »  كشف بالرد
◍ سعر الكشف »  
ههه بهزر معاك من غير فلوس طبعاً ❤️😂
""",reply_to_message_id=message.message_id)
    		
    @bot.message_handler(func=lambda message: message.text and message.text.lower() in ['id', 'ID', 'Id', 'iD', 'ايدي', 'اىدى', 'أيدي', 'أىدى'])
    def iduser(message):
    	randoms = ['إيه الجمال دا يا نجم؟! ✨', 'كده هتخلّي الناس تعمل لوج آوت 🚪', 'الله على الهيبة 🔥', 'عايز الصراحة؟ الصورة محتاجة تحديث 🔁', 'شكلك عامل قلبان هنا ❤️', 'شكلك واخدها بالغصب 📸', 'استعد للغزل، الصورة مولعة ⚡', 'الصورة دي متقدمة لمسابقة أغرب صورة؟ 🏆', 'دا أنت طالع فخم أوي 🕶️', 'أقسم بالله شكلك كأنك مستني الباص 🚌', 'الوسامة بتتكلم عن نفسها 😎', 'ما شاء الله تبارك الله 🌟', 'دي صورة ولا لقطة من فيلم رعب؟ 🎃', 'أنت متأكد إنك صاحي لما صورتها؟ 😴', 'شكلك جاي من فيلم أكشن 🎬', 'يا عم إنت كده بتكسر القلوب 💔+❤️', 'الصورة دي تخوف! 👻', 'شكلك عامل فيها بطل كرتون قديم 📺', 'الصورة دي تستاهل تتحط خلفية موبايل 📱', 'هو إيه القرف دا؟ 😂', 'شكلك هنا مليون دولار 💸','الصورة دي تتحط في المتحف والله 🖼️' ,'آه يا قلبي عالجمال ده 💘' ,'عيني عليك باردة، دي مش صورة دي لوحة فنية 🎨' ,'الصورة دي محتاجة تفسير من علماء النفس 🧠' ,'والله لو في مسابقة أسوأ زوم، كنت كسبت 🔍' ,'هو انت مصور الكاميرا ولا الكاميرا مصوراك؟ 📷' ,'شكلك كأنك مطرود من جروب العيلة 🚫' ,'شكلك طالع تقول "أنا الأسطورة" 🦁' ,'الصورة دي بتقول "أنا مش زي الباقيين" 👑' ,'كده إحنا محتاجين نعملك فانز بيج 📱' ,'الصورة دي بتقول "اصبر يا زمن" ⏳' ,'دي صورة ولا إعلان عطر؟ 🧴+🌹' ,'شكلك واخد الصورة وإنت بتعيط في قلبك 😭' ,'حاسس إنك كنت بتجري من حاجة لما اتصورت 🏃' , 'دي صورة ولا screenshot من CCTV؟ 🛑' , 'إنت كده محتاج ميكب وفلاتر ودعاء كمان 🧞' , 'لما شوفت الصورة حسيت الموبايل عايز ينتحر 📱💀' , 'يا عم شكلك عامل إعلان لشركة ملابس 👔' , 'الصورة دي فيها طاقة مش طبيعية ⚡']
    	user = message.from_user
    	member = bot.get_chat_member(message.chat.id, user.id)
    	status = member.status
    	admin = {"creator": "مالك الجروب","administrator": "مشرف", "member": "عضو","restricted": "مقيّد", "left": "غادر", "kicked": "مطـرود"}.get(status, "غير معروف")
    	random_message = random.choice(randoms)
    	fullname = user.full_name
    	username = user.username or "لا يوجد"
    	user_id = user.id
    	your_photo = bot.get_user_profile_photos(user.id)
    	caption = f"""{random_message}
💎╖ ايدِيڪ ⇇ {user_id}
🐣╢ اسمڪ ⇇ {fullname}
☀️╢ يوزرڪ ⇇ @{username}
🎈╢ نقاطك ⇇ 0
👁╢ رسائلك ⇇ 0
🏅╢ تفاعلك ⇇ غير متفاعل 😒
👮‍♂️╢ رتبتڪ بالبـوت ⇇ {admin}
🌍╢ رتبتڪ بالـروم ⇇ {admin}"""
    	if your_photo.total_count > 0:
    		bot.send_photo(message.chat.id, photo=your_photo.photos[0][0].file_id, caption=caption, reply_to_message_id=message.message_id)
    	else:
    		bot.send_message(message.chat.id, text="لا يوجد صوره " + caption, reply_to_message_id=message.message_id)

    
    @bot.message_handler(func=lambda m: m.text and m.text.lower().startswith("حذف"))
    def delete_messages(message):
    	try:
    		if message.chat.type not in ["group", "supergroup"]:
    			bot.reply_to(message, "⚠️ هذا الأمر يعمل فقط في الجروبات.")
    			return
    		member = bot.get_chat_member(message.chat.id, message.from_user.id)
    		if member.status not in ["administrator", "creator"]:
    			bot.reply_to(message, "⚠️ فقط المشرفين أو المالك يمكنهم استخدام هذا الأمر.")
    			return
    		if not getattr(member, 'can_delete_messages', False) and member.status != "creator":
    			bot.reply_to(message, "⚠️ ليس لديك صلاحية حذف الرسائل.")
    			return
    		parts = message.text.split()
    		if len(parts) < 2 or not parts[1].isdigit():
    			bot.reply_to(message, "❌ استخدم الصيغة الصحيحة: حذف <عدد>")
    			return
    		count = int(parts[1])
    		if count > 100:
    			bot.reply_to(message, "⚠️ لا يمكن حذف أكثر من 100 رسالة في المرة الواحدة.")
    			return
    		deleted = 0
    		message_id = message.message_id
    		for i in range(count):
    			try:
    				bot.delete_message(message.chat.id, message_id - i)
    				deleted += 1
    			except:
    				pass
    		bot.send_message(message.chat.id, f"✅ تم حذف {deleted} رسالة.")
    	except Exception as e:
    		bot.reply_to(message, f"⚠️ حدث خطأ: {e}")
    
    bot.infinity_polling()
    
    
    
def run_created_ai_bot(bot_token):
    bot = telebot.TeleBot(bot_token)

    @bot.message_handler(commands=['start'])
    def start(message):
        bot_data = bots_data.get(bot_token) 
        owner_id = bot_data["owner_id"]

        markup = types.InlineKeyboardMarkup()
        btnworm = types.InlineKeyboardButton('المطور', url=f"tg://user?id={owner_id}")
        markup.add(btnworm)

        bot.send_message(message.chat.id, "🤖 أهلاً بك في بوت wormgpt!", reply_markup=markup)

    @bot.message_handler(func=lambda message: True)
    def worm_ai(message):
        bot.send_chat_action(message.chat.id, 'typing')

        prompt = message.text.strip()
        encoded = urllib.parse.quote(prompt) 

        url = f"http://sii3.moayman.top/DARK/api/wormgpt.php?text={encoded}"
        try:
            response = requests.get(url)
            if response.status_code == 200:
                data = response.json()
                answer = data.get("response", "❌ لم يتم العثور على رد مناسب.")
                bot.reply_to(message, answer)
            else:
                bot.reply_to(message, "⚠️ حدث خطأ أثناء الاتصال بالخدمة.")
        except Exception as e:
            bot.reply_to(message, f"⚠️ خطأ: {e}")

    bot.infinity_polling()
# نخزن المحادثات لكل مستخدم
user_conversations = {}

def run_created_aiq_bot(bot_token):
    bot = telebot.TeleBot(bot_token)

    @bot.message_handler(commands=['start'])
    def start(message):
        bot_data = bots_data.get(bot_token)
        owner_id = bot_data["owner_id"]

        # إعادة تعيين المحادثة عند start
        user_conversations[message.from_user.id] = []

        markup = types.InlineKeyboardMarkup()
        btnm = types.InlineKeyboardButton('المطور', url=f"tg://user?id={owner_id}")
        markup.add(btnm)

        bot.send_message(
            message.chat.id,
            "🤖 أهلاً بك في بوت الذكاء الاصطناعي!\nارسل سؤالك وسأجيبك، وسأتذكر محادثتنا السابقة.",
            reply_markup=markup
        )

    @bot.message_handler(func=lambda message: True)
    def aiq(message):
        bot.send_chat_action(message.chat.id, 'typing')
        user_id = message.from_user.id
        prompt = message.text.strip()

        # لو المستخدم ملوش محادثة سابقة نبدأ واحدة جديدة
        if user_id not in user_conversations:
            user_conversations[user_id] = []

        # نضيف رسالة المستخدم
        user_conversations[user_id].append({"role": "user", "content": prompt})

        try:
            # نجهز نص المحادثة بالكامل
            history_text = "\n".join(
                [f"{m['role']}: {m['content']}" for m in user_conversations[user_id]]
            )

            url = f"http://sii3.moayman.top/DARK/gemini.php?text={urllib.parse.quote(history_text)}"
            response = requests.get(url, timeout=30)

            if response.status_code == 200:
                data = response.json()
                answer = data.get("response", "❌ لم أتمكن من العثور على إجابة.")

                # نضيف رد البوت للتاريخ
                user_conversations[user_id].append({"role": "assistant", "content": answer})

                bot.reply_to(message, answer)
            else:
                bot.reply_to(message, f"⚠️ خطأ في الاتصال بالسيرفر: {response.status_code}")
        except Exception as e:
            bot.reply_to(message, f"⚠️ حدث خطأ: {e}")

    bot.infinity_polling()
    
    
    

def run_created_photo_bot(bot_token):
    bot = telebot.TeleBot(bot_token)

    @bot.message_handler(commands=['start'])
    def start(message):
        bot_data = bots_data.get(bot_token)
        owner_id = bot_data["owner_id"]

        markup = types.InlineKeyboardMarkup()
        btn_dev = types.InlineKeyboardButton("المطور", url=f"tg://user?id={owner_id}")
        btn_photo = types.InlineKeyboardButton("🖼️ انشاء صورة", callback_data="make_ph")
        markup.add(btn_dev, btn_photo)

        bot.send_message(
            message.chat.id,
            "📸 أهلاً بك في بوت إنشاء الصور.\n\n✨ اضغط على الزر ثم أرسل وصف الصورة ليتم إنشاؤها.",
            reply_markup=markup
        )

    @bot.callback_query_handler(func=lambda call: call.data == "make_ph")
    def make_photo_ai(call):
        msg = bot.send_message(call.message.chat.id, "✍️ أرسل وصف الصورة التي تريد إنشاؤها:")
        bot.register_next_step_handler(msg, photo_ai)

    def photo_ai(message):
        prompt = message.text.strip()
        bot.send_chat_action(message.chat.id, "upload_photo")
        bot.reply_to(message, f"⏳ جاري إنشاء الصورة حسب وصفك:\n『 {prompt} 』")

        url = f"http://23.95.85.59/ai/image.php?text={urllib.parse.quote(prompt)}&quality=high&size=512x512"
        response = requests.get(url, timeout=30)

        if response.status_code == 200 and response.headers["Content-Type"].startswith("image"):
            bot.send_photo(message.chat.id, photo=response.content, caption=f"🎨 صورة حسب وصفك:\n『 {prompt} 』")
        else:
            bot.reply_to(message, "⚠️ لم أتمكن من توليد الصورة. قد يكون هناك خطأ في السيرفر أو في الوصف.")

    bot.infinity_polling()
def run_created_edieo_bot(bot_token):
    bot = telebot.TeleBot(bot_token)

    @bot.message_handler(commands=['start'])
    def start(message):
        bot_data = bots_data.get(bot_token)
        owner_id = bot_data["owner_id"]

        markup = types.InlineKeyboardMarkup()
        btn_dev = types.InlineKeyboardButton("المطور", url=f"tg://user?id={owner_id}")
        markup.add(btn_dev)

        bot.send_message(
            message.chat.id,
            "🎥 أهلاً بك في بوت تحويل النص إلى صوت!\n\n✍️ أرسل النص وسأقوم بتحويله إلى صوت.",
            reply_markup=markup
        )

    # دالة تحويل النص إلى صوت
    @bot.message_handler(func=lambda msg: True, content_types=['text'])
    def text_to_voice(message):
        try:
            prompt = message.text.strip()
            bot.send_chat_action(message.chat.id, "record_voice")

            # تجهيز الرابط
            encoded = urllib.parse.quote(prompt)
            url = f"https://sii3.moayman.top/api/voice.php?text={encoded}&voice=nova&style=cheerful+tone"

            # طلب من API
            response = requests.get(url, timeout=30)
            data = response.json()

            # لو رجع لينك الصوت
            if "voice" in data:
                voice_url = data["voice"]
                bot.send_voice(message.chat.id, voice_url, caption=f"🔊 النص اللي كتبته:\n『 {prompt} 』")
            else:
                bot.reply_to(message, "⚠️ لم أتمكن من إنشاء الصوت. حاول مرة أخرى.")

        except Exception as e:
            bot.reply_to(message, f"❌ خطأ: {e}")

    bot.infinity_polling()
@factory_bot.message_handler(commands=['start'])
def start_factory(message):
	markup = types.InlineKeyboardMarkup()
	btn_t = types.InlineKeyboardButton('بوتاتك 🛠️', callback_data ='make_bots')
	markup.add(btn_t)
	factory_bot.send_message(message.chat.id, """👋 مرحباً بك في بوت المصنع

👨‍💻 المطور 1: <a href="tg://user?id=8068784023"> 𝑬𝑳𝑶𝑺𝑻𝑶𝑹𝑨 𝑬𝑳𝑨𝑺𝑳𝒀</a>
👨‍💻 المطور 2: <a href="https://t.me/lTF_l"> 𝑫𝑨𝑹𝑲 𝑯𝑨𝑲𝑬𝑹</a>
📌 اختر من القائمة:""", parse_mode='HTML',reply_markup=markup)
@factory_bot.callback_query_handler(func=lambda call: call.data == 'make_bots')
def make(call):
    markup = types.InlineKeyboardMarkup()
    btn = types.InlineKeyboardButton("🤖 صنع بوت حماية", callback_data="make_protection")
    btn_u = types.InlineKeyboardButton("🤖 صنع بوت wormgpt", callback_data="make_ai")
    btn_w = types.InlineKeyboardButton("🤖 صنع بوت ذكاء اصطناعي", callback_data="make_aiq")
    btn_m = types.InlineKeyboardButton("🤖 صنع بوت انشاء صور", callback_data="make_photo")
    
    btn_n = types.InlineKeyboardButton("🤖 صنع بوت تحويل النص الي صوت", callback_data="make_ask")

    
    markup.add(btn, btn_u)
    markup.add(btn_n)
    markup.add(btn_w, btn_m)

    factory_bot.send_message(
        call.message.chat.id,
        """👋 مرحباً بك في بوت المصنع

👨‍💻 المطور 1: <a href="tg://user?id=8068784023"> 𝑬𝑳𝑶𝑺𝑻𝑶𝑹𝑨 𝑬𝑳𝑨𝑺𝑳𝒀</a>
👨‍💻 المطور 2: <a href="https://t.me/lTF_l"> 𝑫𝑨𝑹𝑲 𝑯𝑨𝑲𝑬𝑹</a>
📌 اختر من القائمة:""",
        parse_mode='HTML',
        reply_markup=markup
    )

@factory_bot.callback_query_handler(func=lambda call: call.data == "make_protection")
def handle_protection_button(call):
    factory_bot.send_message(call.message.chat.id, "🔑 أرسل التوكن لإنشاء بوت الحماية")
    factory_bot.register_next_step_handler(call.message, create_protection_bot)

def create_protection_bot(message):
    token = message.text.strip()
    owner = message.from_user.id

    if not re.match(r'^\d+:[\w-]{35}$', token):
        factory_bot.send_message(message.chat.id, "❌ التوكن غير صالح.")
        return

    if token in bots_data:
        factory_bot.send_message(message.chat.id, "⚠️ هذا التوكن مستخدم بالفعل.")
        return

    bots_data[token] = {"owner_id": owner, "channel": None, "type": "protection"}
    threading.Thread(target=run_created_protection_bot, args=(token,)).start()

    factory_bot.send_message(message.chat.id, f"✅ تم إنشاء بوت الحماية بنجاح!\n📌 التوكن: {token}")

@factory_bot.callback_query_handler(func=lambda call: call.data == "make_ai")
def handle_ai_button(call):
    factory_bot.send_message(call.message.chat.id, "🔑 أرسل التوكن لإنشاء بوت wormgpt")
    factory_bot.register_next_step_handler(call.message, create_ai_bot)

def create_ai_bot(message):
    token = message.text.strip()
    owner = message.from_user.id

    if not re.match(r'^\d+:[\w-]{35}$', token):
        factory_bot.send_message(message.chat.id, "❌ التوكن غير صالح.")
        return

    if token in bots_data:
        factory_bot.send_message(message.chat.id, "⚠️ هذا التوكن مستخدم بالفعل.")
        return

    bots_data[token] = {"owner_id": owner, "channel": None, "type": "ai"}
    threading.Thread(target=run_created_ai_bot, args=(token,)).start()

    factory_bot.send_message(message.chat.id, f"✅ تم إنشاء بوت wormgpt بنجاح!\n📌 التوكن: {token}")       
        
@factory_bot.callback_query_handler(func=lambda call: call.data == 'make_aiq')
def ai(call):
	factory_bot.send_message(call.message.chat.id, '🔑 أرسل التوكن لإنشاء بوت ذكاء اصطناعي')
	factory_bot.register_next_step_handler(call.message, create_aiq_bot)
def create_aiq_bot(message):
    token = message.text.strip()
    owner = message.from_user.id
    if not re.match(r'^\d+:[\w-]{35}$', token):
        factory_bot.send_message(message.chat.id, "❌ التوكن غير صالح.")
        return
    if token in bots_data:
        factory_bot.send_message(message.chat.id, "⚠️ هذا التوكن مستخدم بالفعل.")
        return
    bots_data[token] = {"owner_id": owner, "channel": None, "type": "aiq"}
    threading.Thread(target=run_created_aiq_bot, args=(token,)).start()
    factory_bot.send_message(message.chat.id, f"✅ تم إنشاء بوت ذكاء اصطناعي بنجاح!\n📌 التوكن: {token}")

@factory_bot.callback_query_handler(func=lambda call: call.data == 'make_photo')
def photo(call):
	factory_bot.send_message(call.message.chat.id, '🔑 أرسل التوكن لإنشاء بوت انشاء صور بالذكاء الاصطناعي')
	factory_bot.register_next_step_handler(call.message, create_photo_bot)
	
def create_photo_bot(message):
    token = message.text.strip()
    owner = message.from_user.id
    if not re.match(r'^\d+:[\w-]{35}$', token):
        factory_bot.send_message(message.chat.id, "❌ التوكن غير صالح.")
        return
    if token in bots_data:
        factory_bot.send_message(message.chat.id, "⚠️ هذا التوكن مستخدم بالفعل.")
        return
    bots_data[token] = {"owner_id": owner, "channel": None, "type": "ai_photo"}
    threading.Thread(target=run_created_photo_bot, args=(token,)).start()
    factory_bot.send_message(message.chat.id, f"✅ تم إنشاء بوت انشاء صور بالذكاء الاصطناعي بنجاح!\n📌 التوكن: {token}")

@factory_bot.callback_query_handler(func=lambda call: call.data == 'make_ask')
def edieo(call):
	factory_bot.send_message(call.message.chat.id, '🔑 أرسل التوكن لإنشاء بوت تحويل النص الي صوت')
	factory_bot.register_next_step_handler(call.message, create_edieo_bot)
def create_edieo_bot(message):
    token = message.text.strip()
    owner = message.from_user.id
    if not re.match(r'^\d+:[\w-]{35}$', token):
        factory_bot.send_message(message.chat.id, "❌ التوكن غير صالح.")
        return
    if token in bots_data:
        factory_bot.send_message(message.chat.id, "⚠️ هذا التوكن مستخدم بالفعل.")
        return
    bots_data[token] = {"owner_id": owner, "channel": None, "type": "ai_edieo"}
    threading.Thread(target=run_created_edieo_bot, args=(token,)).start()
    factory_bot.send_message(message.chat.id, f"✅ تم إنشاء بوت تحويل النص الي صوت بنجاح!\n📌 التوكن: {token}")

print("🤖 بوت المصنع يعمل الآن ...")
factory_bot.infinity_polling()