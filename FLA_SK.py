from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Khushal Parihar - Cybersecurity Expert</title>
  <style>
    body {
      font-family: Arial, sans-serif;
      background: #f0f2f5;
      margin: 0;
      padding: 0;
    }

    .resume-container {
      width: 800px;
      margin: 40px auto;
      background: #ffffff;
      padding: 35px;
      border-radius: 10px;
      box-shadow: 0px 0px 20px rgba(0,0,0,0.15);
    }

    h1 {
      font-size: 36px;
      margin-bottom: 5px;
      color: #222;
    }

    h2 {
      margin-top: 30px;
      border-bottom: 2px solid #ddd;
      padding-bottom: 5px;
      color: #333;
    }

    .header {
      text-align: center;
    }

    .contact {
      font-size: 15px;
      margin-top: 10px;
      color: #444;
    }

    .section p {
      line-height: 1.7;
      color: #333;
    }

    ul {
      padding-left: 25px;
    }

    li {
      margin-bottom: 6px;
      color: #333;
    }

    .bold {
      font-weight: bold;
    }

    .title {
      font-size: 18px;
      color: #555;
    }
  </style>
</head>
<body>

  <div class="resume-container">

    <!-- Header -->
    <div class="header">
      <h1>Khushal Parihar</h1>
      <p class="title">Cybersecurity Expert</p>
      <p class="contact">
        Email: khushal.parihar@example.com | 
        Phone: +91 98765 43210 | 
        Location: Bengaluru, India
      </p>
    </div>

    <!-- Summary -->
    <h2>Professional Summary</h2>
    <p>
      Cybersecurity Specialist with 4+ years of hands-on experience in threat analysis, penetration testing, and securing enterprise networks. 
      Skilled in identifying vulnerabilities, mitigating cyber attacks, and implementing security policies using industry-standard tools and frameworks. 
      Passionate about ethical hacking, digital forensics, and protecting systems from modern cyber threats.
    </p>

    <!-- Skills -->
    <h2>Core Skills</h2>
    <ul>
      <li>Penetration Testing (Web, Network, Mobile)</li>
      <li>Vulnerability Assessment & Management</li>
      <li>SIEM Tools (Splunk, IBM QRadar, ELK Stack)</li>
      <li>Network Security & Firewall Configuration</li>
      <li>Digital Forensics & Incident Response</li>
      <li>Linux Security | Shell Scripting | Python Automation</li>
      <li>OWASP Top 10 | Nmap | BurpSuite | Metasploit | Wireshark</li>
    </ul>

    <!-- Experience -->
    <h2>Professional Experience</h2>

    <p class="bold">Cybersecurity Analyst — SecureWave Technologies (2022–Present)</p>
    <ul>
      <li>Performed advanced penetration tests and vulnerability scanning across enterprise infrastructure.</li>
      <li>Monitored and analyzed security events using SIEM dashboards.</li>
      <li>Responded to real-time security incidents and mitigated network intrusions.</li>
      <li>Conducted phishing simulations and user security awareness training for 500+ employees.</li>
    </ul>

    <p class="bold">Junior Cybersecurity Engineer — CyberGuard Solutions (2020–2022)</p>
    <ul>
      <li>Assisted in security audits and compliance assessments (ISO 27001, NIST).</li>
      <li>Configured IDS/IPS systems and strengthened firewall rules.</li>
      <li>Analyzed malware behavior in sandboxed environments.</li>
      <li>Developed Python automation scripts for log analysis and threat detection.</li>
    </ul>

    <!-- Education -->
    <h2>Education</h2>
    <p>
      B.Tech in Computer Science (Cybersecurity Specialization)<br>
      Indian Institute of Technology — 2016–2020
    </p>

    <!-- Certifications -->
    <h2>Certifications</h2>
    <ul>
      <li>Certified Ethical Hacker (CEH)</li>
      <li>Cisco Certified Support Technician (CCST) Cybersecurity</li>
      <li>CompTIA Security+</li>
      <li>EC-Council Certified SOC Analyst</li>
      <li>Offensive Security Wireless Professional (OSWP)</li>
      <li>CompTIA CySA+ (Cybersecurity Analyst)</li>
      <li>ISACA CISA</li>
      <li>ISACA CISM</li>
    </ul>
  </div>
</body>
</html>
    """


if __name__ == "__main__":
    app.run(debug=True)
