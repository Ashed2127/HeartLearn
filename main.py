import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from dotenv import load_dotenv

# Import your core logic
from core.course_gen import generate_lesson_plan
from core.cloner import clone_voice
from core.video_maker import create_video_lesson

load_dotenv()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Welcome to HeartLearn!\n\n"
        "1️⃣ Send me a **Photo** (this will be the background).\n"
        "2️⃣ Send me a **Voice Note** (this will be the cloned voice).\n"
        "3️⃣ Type a **Topic** to generate your AI video!"
    )

async def handle_media(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Determine if it's a photo or voice
    if update.message.photo:
        file = await update.message.photo[-1].get_file()
        path = "assets/background.jpg"
        await file.download_to_drive(path)
        await update.message.reply_text("✅ Background saved to assets!")
        
    elif update.message.voice or update.message.audio:
        file = await (update.message.voice or update.message.audio).get_file()
        path = "assets/sample_voice.wav"
        await file.download_to_drive(path)
        await update.message.reply_text("✅ Voice sample saved to assets!")

async def handle_topic(update: Update, context: ContextTypes.DEFAULT_TYPE):
    topic = update.message.text
    
    # Check if assets exist
    if not os.path.exists("assets/background.jpg") or not os.path.exists("assets/sample_voice.wav"):
        await update.message.reply_text("❌ Assets missing! Please send a photo and voice note first.")
        return

    await update.message.reply_text(f"🚀 Processing '{topic}'... Link in bio.")

    # Run the engine
    script = generate_lesson_plan(topic)
    audio_path = "temp/output_audio.wav"
    clone_voice(script, "assets/sample_voice.wav", audio_path)
    
    video_path = "exports/final_lesson.mp4"
    create_video_lesson(audio_path, video_path, "assets/background.jpg")
    
    await update.message.reply_video(video=open(video_path, 'rb'), caption="Here is your lesson! 🔥")

if __name__ == "__main__":
    app = Application.builder().token(os.getenv("BOT_TOKEN")).build()
    
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.PHOTO | filters.VOICE | filters.AUDIO, handle_media))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_topic))
    
    print("HeartLearn is listening...")
    app.run_polling()