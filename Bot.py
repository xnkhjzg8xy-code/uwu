import telebot
from telebot import types
import random,os,time
tok = "token"

#توكنك هنا


bot = telebot.TeleBot(tok)
 
@bot.message_handler(commands=["start"])
def start(message):
 s=message.from_user.username
 name = f"[{message.from_user.first_name}](t.me/{s})"
 ke = types.InlineKeyboardMarkup()
 rr = types.InlineKeyboardButton(text='Email:pass',callback_data='qw')
 rt = types.InlineKeyboardButton(text='user:pass',callback_data='qe')
 ry = types.InlineKeyboardButton(text='name',callback_data='qr')
 ru = types.InlineKeyboardButton(text='ID Me',callback_data='qt')
 ke.row(rr,rt)
 ke.row(ry,ru)
 bot.send_message(message.chat.id,f'*اهلا بك عزيزي في بوت صنع كومبو*',parse_mode="markdown",reply_markup=ke)

@bot.callback_query_handler(func=lambda call: True)
def message(call):
 s = call.from_user.username
 n = call.from_user.first_name
 u = call.from_user.id
 name = f"[{call.from_user.first_name}](t.me/{s})"
 if call.data == 'qw':
  bot.send_message(call.message.chat.id,f'<b>مهلا يا [ {n} ] انتضر يتم صنع اللسته الان</b>',parse_mode='HTML')
  time.sleep(5)
  
  with open(f"list.txt", "w") as file:
   for i in range(1000):
    use = str(''.join(random.choice('qwertyuioplkjhgfdsazxcvbnm1234567890') for i in range(8)))
    do = random.choice(["@gmail.com","@yahoo.com","@hotmail.com","@aol.com"])
    user = use+do
    pas = random.choice(["Aa123123","Ae123456","Aa123456","qqwweerrtt","1122334455","112233332211","0987654321","123456654321","07800780","19991999","aliali123","aliali2000","ali1999","zzxxccvvbbnnmm","mmnnbbvvccxxzz","aassddff","aassddffgg","zxcvbnmzxcvb","19991999","19981998","19971997","20002000","20012001","20042004"])
    nas = f"{user}:{pas}"
    file.write(nas+"\n")
  with open(f"list.txt", "rb") as file:
   nad = '''<b>
تم صنع اللسته بنجاح ☑️

نوع اللسته : email:pass
عدد اللسته : 1000
الدومينات : gmail,hotmail,aol,yahoo
الرموز : تم اختيارها منقبل المبرمج
تمت بواسطه @PY_50
</b>'''
   bot.send_document(call.message.chat.id,file,caption=nad,parse_mode="HTML")
   os.remove("list.txt")
 elif call.data == 'qe':
  bot.send_message(call.message.chat.id,f'<b>مهلا يا [ {n} ] انتضر يتم صنع اللسته الان</b>',parse_mode='HTML')
  time.sleep(5)
  
  with open(f"list.txt", "w") as file:
   for i in range(1000):
    user = str(''.join(random.choice('qwertyuioplkjhgfdsazxcvbnm1234567890_.') for i in range(5)))
    pas = random.choice(["Aa123123","Ae123456","Aa123456","qqwweerrtt","1122334455","112233332211","0987654321","123456654321","07800780","19991999","aliali123","aliali2000","ali1999","zzxxccvvbbnnmm","mmnnbbvvccxxzz","aassddff","aassddffgg","zxcvbnmzxcvb","19991999","19981998","19971997","20002000","20012001","20042004"])
    nas = f"{user}:{pas}"
    file.write(nas+"\n")
  with open(f"list.txt", "rb") as file:
   nad = '''<b>
تم صنع اللسته بنجاح ☑️

نوع اللسته : user:pass
عدد اللسته : 1000
الرموز : تم اختيارها منقبل المبرمج
تمت بواسطه @PY_50
</b>'''
   bot.send_document(call.message.chat.id,file,caption=nad,parse_mode="HTML")
   os.remove("list.txt")
  
 elif call.data == 'qr':
  bot.send_message(call.message.chat.id,f'<b>name : {n}</b>',parse_mode='HTML')
  
 elif call.data == 'qt':
  bot.send_message(call.message.chat.id,f'*ID : {u}*',parse_mode='MarkdownV2')
 
print('start')
bot.infinity_polling()
