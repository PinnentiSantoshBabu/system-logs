sudo systemctl enable Jenkins
sudo systemctl start Jenkins
http://localhost:8080
mkdir Jenkins
cd Jenkins
vim app.py
print("Hello from Jenkins CI/CD Pipeline!")
vim test.py
def test_message():
 assert "Hello" in "Hello from Jenkins CI/CD Pipeline!"
vim requirements.txt
pytest
vim Jenkinsfile
pipeline {
 agent any
 stages {
 stage('Checkout') {
 steps {
 git branch: 'main', url: 'https://github.com/Nikhil-0-9/jenkins.git'
 }
 }
 stage('Build & Test') {
 steps {
 sh 'echo "Building project..."'
 sh 'pytest > result.log || true'
 sh 'cat result.log'
 }
 }
 stage('Deploy') {
 steps {
 sh 'echo "Deploying application..."'
 }
 }
 }
}
Git init
Git add .
Git commit -m “bla bla bla”
Git branch -M main
Git remote add origin <Link>
Git push -u origin main
Jenkins
New item -> name something -> pipeline -> ok
Definition with scm
Scm -> git
Repo url
Credentials add -> username and token as password save
Build now tick mark we get
