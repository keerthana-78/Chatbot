import tkinter as tk
from tkinter import scrolledtext, ttk
import threading
import queue
import ollama
import speech_recognition as sr
import pyttsx3
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class VoiceChatbot:
    def __init__(self, root):
        self.root = root
        self.root.title("Voice Chatbot with Ollama")
        self.root.geometry("800x600")
        
        # Speech recognition setup
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        
        # Text-to-speech setup
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', 150)  # Speed of speech
        
        # Message queue for thread-safe operations
        self.message_queue = queue.Queue()
        
        # Create GUI
        self.create_widgets()
        
        # Check for messages in the queue periodically
        self.root.after(100, self.process_queue)
    
    def create_widgets(self):
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Chat display
        self.chat_display = scrolledtext.ScrolledText(
            main_frame, wrap=tk.WORD, state='disabled', height=20
        )
        self.chat_display.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # Controls frame
        controls_frame = ttk.Frame(main_frame)
        controls_frame.pack(fill=tk.X)
        
        # Voice input button
        self.voice_btn = ttk.Button(
            controls_frame, 
            text="🎤 Hold to Speak", 
            command=self.start_listening
        )
        self.voice_btn.pack(side=tk.LEFT, padx=5)
        
        # Stop button
        self.stop_btn = ttk.Button(
            controls_frame,
            text="Stop Speaking",
            command=self.stop_speaking,
            state=tk.DISABLED
        )
        self.stop_btn.pack(side=tk.LEFT, padx=5)
        
        # Clear button
        clear_btn = ttk.Button(
            controls_frame,
            text="Clear Chat",
            command=self.clear_chat
        )
        clear_btn.pack(side=tk.RIGHT, padx=5)
        
        # Status bar
        self.status_var = tk.StringVar()
        self.status_var.set("Ready")
        status_bar = ttk.Label(
            self.root, 
            textvariable=self.status_var,
            relief=tk.SUNKEN,
            anchor=tk.W
        )
        status_bar.pack(fill=tk.X, side=tk.BOTTOM)
    
    def start_listening(self):
        self.update_status("Listening... Speak now")
        self.voice_btn.config(state=tk.DISABLED)
        
        # Start listening in a separate thread
        threading.Thread(
            target=self.listen_and_recognize, 
            daemon=True
        ).start()
    
    def listen_and_recognize(self):
        try:
            with self.microphone as source:
                self.recognizer.adjust_for_ambient_noise(source)
                audio = self.recognizer.listen(source, timeout=5)
            
            # Recognize speech using Google Web Speech API
            user_message = self.recognizer.recognize_google(audio)
            
            # Add user message to chat
            self.add_message(f"You: {user_message}", "user")
            
            # Get bot response in a separate thread
            threading.Thread(
                target=self.get_bot_response, 
                args=(user_message,),
                daemon=True
            ).start()
            
        except sr.WaitTimeoutError:
            self.message_queue.put(("status", "Listening timed out"))
        except sr.UnknownValueError:
            self.message_queue.put(("status", "Could not understand audio"))
        except sr.RequestError as e:
            self.message_queue.put(("status", f"Recognition error: {str(e)}"))
        except Exception as e:
            logger.error(f"Error in speech recognition: {str(e)}")
            self.message_queue.put(("status", "Error in speech recognition"))
        finally:
            self.message_queue.put(("enable_btn", True))
    
    def get_bot_response(self, user_message):
        try:
            self.update_status("Generating response...")
            
            # Generate response using Ollama with Llama3
            response = ollama.generate(
                model='llama3.2',
                prompt=user_message,
                options={
                    'temperature': 0.7,
                    'max_tokens': 500
                }
            )
            
            bot_response = response.get('response', 'Sorry, I could not generate a response.')
            
            # Add bot response to chat
            self.add_message(f"Bot: {bot_response}", "bot")
            
            # Speak the response
            self.speak(bot_response)
            
            self.update_status("Ready")
            
        except Exception as e:
            logger.error(f"Error generating response: {str(e)}")
            self.message_queue.put(("status", "Error generating response"))
    
    def speak(self, text):
        self.message_queue.put(("speak", text))
        self.message_queue.put(("disable_stop_btn", False))
    
    def stop_speaking(self):
        self.engine.stop()
        self.message_queue.put(("enable_stop_btn", True))
        self.update_status("Ready")
    
    def add_message(self, message, sender):
        self.chat_display.config(state=tk.NORMAL)
        self.chat_display.insert(tk.END, message + "\n\n")
        self.chat_display.config(state=tk.DISABLED)
        self.chat_display.see(tk.END)
    
    def clear_chat(self):
        self.chat_display.config(state=tk.NORMAL)
        self.chat_display.delete(1.0, tk.END)
        self.chat_display.config(state=tk.DISABLED)
    
    def update_status(self, message):
        self.message_queue.put(("status", message))
    
    def process_queue(self):
        try:
            while True:
                try:
                    task, *args = self.message_queue.get_nowait()
                    
                    if task == "status":
                        self.status_var.set(args[0])
                    elif task == "enable_btn":
                        self.voice_btn.config(state=tk.NORMAL)
                    elif task == "speak":
                        self.engine.say(args[0])
                        self.engine.runAndWait()
                        self.message_queue.put(("enable_stop_btn", True))
                    elif task == "disable_stop_btn":
                        self.stop_btn.config(state=tk.NORMAL)
                    elif task == "enable_stop_btn":
                        self.stop_btn.config(state=tk.DISABLED)
                    
                except queue.Empty:
                    break
        except Exception as e:
            logger.error(f"Error processing queue: {str(e)}")
        
        self.root.after(100, self.process_queue)

if __name__ == "__main__":
    root = tk.Tk()
    app = VoiceChatbot(root)
    root.mainloop()