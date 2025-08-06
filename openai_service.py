import os
import logging
from openai import OpenAI

# the newest OpenAI model is "gpt-4o" which was released May 13, 2024.
# do not change this unless explicitly requested by the user
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")

if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY environment variable is required")

openai_client = OpenAI(api_key=OPENAI_API_KEY)

def transcribe_audio(audio_file_path):
    """
    Transcribe audio file using OpenAI Whisper API
    
    Args:
        audio_file_path (str): Path to the audio file
        
    Returns:
        str: Transcribed text
        
    Raises:
        Exception: If transcription fails
    """
    try:
        with open(audio_file_path, "rb") as audio_file:
            response = openai_client.audio.transcriptions.create(
                model="whisper-1", 
                file=audio_file,
                response_format="text"
            )
        
        if not response or len(response.strip()) < 5:
            raise Exception("Transcription resulted in very short or empty text")
            
        return response
        
    except Exception as e:
        logging.error(f"Error transcribing audio: {str(e)}")
        raise Exception(f"Failed to transcribe audio: {str(e)}")

def summarize_text(text):
    """
    Summarize text using OpenAI GPT-4o
    
    Args:
        text (str): Text to summarize
        
    Returns:
        str: Summarized text in bullet points
        
    Raises:
        Exception: If summarization fails
    """
    try:
        if not text or len(text.strip()) < 10:
            raise Exception("Text is too short to summarize")
        
        prompt = f"""
        Please analyze the following meeting transcript and create a comprehensive summary in bullet points.
        Focus on:
        - Key decisions made
        - Action items and responsibilities
        - Important discussion points
        - Next steps or follow-ups
        
        Format the response as clear, concise bullet points that capture the essence of the meeting.
        
        Transcript:
        {text}
        """
        
        response = openai_client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {
                    "role": "system", 
                    "content": "You are an expert meeting minutes assistant. Create clear, actionable summaries from meeting transcripts."
                },
                {"role": "user", "content": prompt}
            ],
            max_tokens=1000,
            temperature=0.3
        )
        
        summary = response.choices[0].message.content
        
        if not summary or len(summary.strip()) < 10:
            raise Exception("Summarization resulted in very short or empty text")
            
        return summary
        
    except Exception as e:
        logging.error(f"Error summarizing text: {str(e)}")
        raise Exception(f"Failed to summarize text: {str(e)}")
