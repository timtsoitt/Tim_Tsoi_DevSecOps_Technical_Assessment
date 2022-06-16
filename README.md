# Q1: Set up a website with CI/CD pipeline with security controls enabled
Link: https://timtsoitt.netlify.app/

# Q2: SQL Injection

- Assuming you are user 21406f6d-787f-4db2-b02b-d38e3f892133, how to get the private data of user ed8fd34e-3c57-47f9-9cfa-594bb74ca8b5 by sql injection ?
```
# Copy the node.js server code snippet as app.js
node app.js
curl "http://127.0.0.1:3000?user=\"or%20user!=\""
```

- How to prevent sql injection vulnerability above by improving the flawed code?
  - Implement input validation/ sanitization, let say filter specical characters (--, //, ", ') that can be used to exploit sql injection.
  - Prepared Statements 

- How to prevent sql injection vulnerability above by applying infrastructural tools
  - Set WAF in front of the servers.

- How to automate a sql injection security test with CI/CD systems?
  - Use static code analysis tools such as SonarQube, and show the result in status check section.
  - Deploy the application to a sandbox envirnoment and use DAST tools to test against it.

# Q3: Implement a secure file encryptor with KMS
```
# Setup AWSCLI credential

# Setup a virtual environment
pip3 install pipenv
pipenv shell

# Generate a random file > 10M
size=$( echo 100M | numfmt --from=iec )
openssl rand -out myfile "$size"

# Encrypt and decrypt using a symmetric key
python main.py -e --in myfile --out foo.file.enc --key arn:aws:kms:<region>:<account id>:key/<kms key id>
python main.py -d --in foo.file.enc --out foo.file --key arn:aws:kms:<region>:<account id>:key/<kms key id>

# If it is an empty output, two files are the same.
diff myfile foo.file
```