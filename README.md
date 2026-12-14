1.Create the repo on GitHub and clone it
git clone https://github.com/muzammil-hue/Uptime-Checker-Script-Git.git
cd Uptime-Checker-Script-Git/

2.Create sites.txt and add links
touch sites.txt
Add one link per line:
https://www.youtube.com/
https://pk.indeed.com/
https://aryplus.tv/
https://unsplash.com/
https://example.invalid

3. Install Python and create a virtual environment
sudo apt install python3-full python3-venv
python3 -m venv venv
source venv/bin/activate
pip install requests

4. Run the script
python3 check.py; echo $?

5. Save the dependencies
pip freeze > requirements.txt
pip install pipreqs
pipreqs . --force

6. Commit the files
git add check.py
git commit -m "script successfully working"

git add requirements.txt
git commit -m "Add requirement.txt with project dependenices"

git add sites.txt
git commit -m "Add links"

touch gitignore
git add gitignore
git commit -m "Add gitignore"

7. Push to GitHub
git remote add origin https://github.com/muzammil-hue/Uptime-Checker-Script-Git.git
git push -u origin main


<img width="602" height="293" alt="image" src="https://github.com/user-attachments/assets/6a761685-6d15-4306-a303-54cfc3627cbe" />
