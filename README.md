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

8. Install Docker Desktop and check Docker.
docker run hello-world

9. Create Dockerfile and .dockerignore.
Add the following to Dockerfile.

FROM python:3.12-slim
WORKDIR /app
RUN pip install --no-cache-dir requests
COPY check.py sites.txt ./
CMD ["python", "check.py"]

Add the following to .dockerignore.
.git
__pycache__
*.pyc
.venv
venv
results
*.txt
!sites.txt

10. Build the Docker image.
docker build -t uptimewatch .

11. Run the container with a volume.
mkdir -p results
docker run -v "$(pwd)/results:/app/results" uptimewatch
For PowerShell use the following commands.
New-Item -ItemType Directory -Force results
docker run --mount "type=bind,source=$($PWD.Path)/results,target=/app/results" uptimewatch

12.Check the saved results.
Open results/history.json.
Example output
[
  {
    "time": "2026-12-15T10:00:00+00:00",
    "site": "https://www.youtube.com/",
    "status": "UP",
    "status_code": 200,
    "response_time_ms": 125
  }
]

13. Run the container again and confirm that new results are added to the existing history.
docker run -v "$(pwd)/results:/app/results" uptimewatch

14. Configure environment variables if needed.
The default settings are CHECK_TIMEOUT=5, SITES_FILE=sites.txt and
HISTORY_FILE=results/history.json.

CHECK_TIMEOUT=10 python3 check.py

15.Commit Docker and README updates and push to GitHub.
git add Dockerfile .dockerignore README.md check.py
git commit -m "Add Docker support and result history"
git push origin main
