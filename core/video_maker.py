from moviepy import ImageClip, AudioFileClip

def create_video_lesson(audio_path, output_path, image_path):
    # Use the image the user uploaded
    img = ImageClip(image_path)
    audio = AudioFileClip(audio_path)
    
    video = img.set_audio(audio).set_duration(audio.duration)
    # Use 'libx264' for Telegram compatibility
    video.write_videofile(output_path, fps=24, codec="libx264", audio_codec="aac")
    return output_path