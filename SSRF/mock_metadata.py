# mock_metadata.py - Simulates cloud metadata service
from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/latest/meta-data/')
def metadata_root():
    return """<html>
    <head><title>Instance Metadata</title></head>
    <body>
    <a href="ami-id">ami-id</a>
    <a href="instance-id">instance-id</a>
    <a href="local-ipv4">local-ipv4</a>
    <a href="public-keys/">public-keys/</a>
    <a href="security-credentials/">security-credentials/</a>
    <a href="iam/">iam/</a>
    </body>
    </html>"""

@app.route('/latest/meta-data/ami-id')
def ami_id():
    return "ami-12345678"

@app.route('/latest/meta-data/instance-id')
def instance_id():
    return "i-1234567890abcdef0"

@app.route('/latest/meta-data/local-ipv4')
def local_ipv4():
    return "172.31.42.123"

@app.route('/latest/meta-data/iam/security-credentials/')
def iam_roles():
    return "ssrf-lab-role"

@app.route('/latest/meta-data/iam/security-credentials/ssrf-lab-role')
def iam_credentials():
    return jsonify({
        "Code": "Success",
        "Type": "AWS-HMAC",
        "AccessKeyId": "AKIAIOSFODNN7EXAMPLE",
        "SecretAccessKey": "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY",
        "Token": "mock-session-token",
        "Expiration": "2025-12-31T23:59:59Z"
    })

@app.route('/latest/user-data')
def user_data():
    return "#!/bin/bash\necho 'This is sensitive user data'"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8085)