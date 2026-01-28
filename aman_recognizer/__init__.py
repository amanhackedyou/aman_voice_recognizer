from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from time import sleep
import os
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import mtranslate as mt

from chromedriver_autoinstaller import install


class SpeechRecognizer:
    lang = ""
    
    def __init__(self, lang="en"):
        self.lang = lang
        self.current_dir = os.path.dirname(os.path.abspath(__file__))

        
        self.HtmlCode = HtmlCode = '''<!DOCTYPE html>
        <html lang="en">
        <head>
            <title>Speech Recognition</title>
        </head>
        <body>
            <button id="start" onclick="startRecognition()">Start Recognition</button>
            <button id="end" onclick="stopRecognition()">Stop Recognition</button>
            <p id="output"></p>
            <script>
                const output = document.getElementById('output');
                let recognition;

                function startRecognition() {
                    recognition = new webkitSpeechRecognition() || new SpeechRecognition();
                    recognition.lang = '';
                    recognition.continuous = true;

                    recognition.onresult = function(event) {
                        const transcript = event.results[event.results.length - 1][0].transcript;
                        output.textContent += transcript;
                    };

                    recognition.onend = function() {
                        recognition.start();
                    };
                    recognition.start();
                }

                function stopRecognition() {
                    recognition.stop();
                    output.innerHTML = "";
                }
            </script>
        </body>
        </html>'''

        self.HtmlCode = str(HtmlCode).replace("recognition.lang = '';", f"recognition.lang = '{lang}';")

        with open(rf"{self.current_dir}/Data/Voice.html", "w") as f:
            f.write(self.HtmlCode)
            
        

        self.Link = f"{self.current_dir}/Data/Voice.html"


        self.chrome_options = Options()
        self.user_agent = "Mozilla/5.0 (Linux; Android 8.0.0; SM-G955U Build/R16NW) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/116.0.0.0 Mobile Safari/537.36"
        self.chrome_options.add_argument(f"user-agent={self.user_agent}")
        self.chrome_options.add_argument("--use-fake-ui-for-media-stream")
        self.chrome_options.add_argument("--use-device-ui-for-media-stream")
        self.chrome_options.add_argument("--headless=new")
        self.chrome_options.add_argument("--disable-gpu")  # Disable GPU hardware acceleration
        self.chrome_options.add_argument("--disable-background-networking")
        self.chrome_options.add_argument("--disable-extensions")
        self.chrome_options.add_argument("--disable-sync")
        self.chrome_options.add_argument("--disable-translate")
        self.chrome_options.add_argument("--disable-features=NetworkService,NetworkServiceInProcess")
        # chrome_options.add_argument("--no-sandbox")  # Add this if running in environments like Docker
        # chrome_options.add_argument("--disable-dev-shm-usage")  # Mitigate shared memory issues

        # Initilizing the Chrome driver
        self.service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=self.service, options=self.chrome_options)


        # Define the path for temp files
        self.TempDirPath = rf"{self.current_dir}/Frontend/Files"
        
    def SetAssistantStatus(self, Status):
        with open(rf"{self.TempDirPath}/Status.data", "w", encoding="utf-8") as file:
            file.write(Status)

    def QueryModifier(self, Query):
        new_query = str(Query).lower().strip()
        query_words = new_query.split()
        question_words = ["how", "what", "who", "where", "when", "why", "which", "whose", "whom", "can you", "what's", "where's", "how's", "can't you", "cannot you"]
        
        if any(word + " " in new_query for word in question_words):
            if query_words[-1][-1] in ['.', '?', '!']:
                new_query = new_query[:-1]+"?"
            else:
                new_query += "?"
        else:
            if query_words[-1][-1] in ['.', '?', '!']:
                new_query = new_query[:-1]+"."
            else:
                new_query += "."
                
        return new_query.capitalize()

    def UniversalTranslator(self, Text):
        english_translation = mt.translate(Text, "en", "auto")
        return english_translation.capitalize()


    def recognize(self):
        self.driver.get("file:///"+self.Link)
        self.driver.find_element(by=By.ID, value="start").click()
        
        while True:
            try:
                Text = self.driver.find_element(by=By.ID, value="output").text
                
                if Text:
                    self.driver.find_element(by=By.ID, value="end").click()
                    
                    if self.lang.lower() == "en" or "en" in self.lang.lower():
                        return self.QueryModifier(Text)
                    else:
                        self.SetAssistantStatus("Translating...")
                        return self.QueryModifier(self.UniversalTranslator(Text))
            except Exception as e: print(e)
                
                

class TTS:
    def __init__(self):
        # Install ChromeDriver
        self.chrome_path = install()

        # Set up Chrome options
        self.chrome_options = Options()

        self.chrome_options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3")
        self.chrome_options.add_argument("--headless=new")

        # Start the Service
        self.service = Service(executable_path=self.chrome_path)

        # Start the WebDriver
        self.driver = webdriver.Chrome(service=self.service, options=self.chrome_options)

        self.driver.get("https://readloud.net/english/british/1-male-voice-brian.html")

        self.script = """function mediaElementIsPlaying(el) {
        return el && el.currentTime > 0 && !el.paused && !el.ended && el.readyState > 2;
        }

        // Check if any audio element is playing
        const audioIsPlaying = !![...document.getElementsByTagName('audio')].find((el) => mediaElementIsPlaying(el));

        // If either audio or video is playing, return true
        return audioIsPlaying;"""

    def speak(self, text):
        try:
            textarea = self.driver.find_element(By.NAME, "but1")
            textarea.clear()
            textarea.send_keys(text)

            submit = self.driver.find_element(By.NAME, "butt0")
            submit.click()

            while 1:
                playing = self.driver.execute_script(self.script)
                if not playing:
                    break
                sleep(0.1)

        except Exception as e:
            print(e)
            print("Restarting website")
            self.driver.get("https://readloud.net/english/british/1-male-voice-brian.html")
            self.speak(text)

if __name__ == "__main__":
    text = SpeechRecognizer().recognize()
    print(text)
    # TTS().speak(Text)
    # Speak(Text)
    # print(Text)
    # TTS().speak("Hey Boss, All set. You're good to go!")
        