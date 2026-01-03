import os 
import eel 

eel.init('www')

os.system('start chrome.exe --app="http://localhost:8000/assets/index.html"')

eel.start('assets/index.html', mode='chrome',host="localhost", block=True)