import telebot
import qrcode
import requests

# আপনার নতুন টোকেনটি এখানে বসান
TOKEN = '8396826141:AAE2-x_xX_1KGkWrSGTMiRPep6Kk7PWvwv4'
bot = telebot.TeleBot(TOKEN)

# ছবি অনলাইনে আপলোড করার ফাংশন
def upload_to_imgbb(image_path):
    API_KEY = "8f375057d383984d6349942a27891392"
    with open(image_path, "rb") as file:
        response = requests.post(
            "https://api.imgbb.com/1/upload",
            params={"key": API_KEY},
            files={"image": file}
        )
    return response.json()['data']['url']

@bot.message_handler(content_types=['photo'])
def handle_photo(message):
    bot.reply_to(message, "ছবিটি প্রসেস করছি, অনুগ্রহ করে অপেক্ষা করুন...")

    file_id = message.photo[-1].file_id
    file_info = bot.get_file(file_id)
    downloaded_file = bot.download_file(file_info.file_path)

    with open("temp_image.jpg", "wb") as new_file:
        new_file.write(downloaded_file)

    image_url = upload_to_imgbb("temp_image.jpg")

    qr = qrcode.make(image_url)
    qr.save("my_qr.png")

    with open("my_qr.png", "rb") as photo:
        bot.send_photo(
            message.chat.id,
            photo,
            caption=f"আপনার কিউআর কোড তৈরি হয়েছে! এটি স্ক্যান করলে সরাসরি ছবিটি দেখা যাবে।\n\nলিংক: {image_url}"
        )

print("বট সচল হয়েছে...")
bot.polling()
