import pyfiglet
import ipaddress
from urllib.parse import urlparse
from termcolor import colored
def if_domen_or_ip (user):
     for check in user:
         try:
             ipaddress.ip_address(check)
             return True
         except ValueError:
              continue
     return False        
def number_of_keywoeds(nameURL):
     keywords= ["login", "verify", "account", "banking", "secure", "update", "password"]
     found_keyword=[keyw for keyw in keywords if keyw in str(nameURL).lower()]
     return found_keyword

def nameoproject (name="PhishGuard")->str:
     line="="*60
     print(colored(line.center(80)))
     name=pyfiglet.figlet_format(name,font="doom",justify="center")
     print(colored(name,"cyan"))
     print(colored(line.center(80)))
def readURL():
     nameURL=input("\n[+] enter target URL : ".title()).strip()
     return nameURL
def areyousure():
     while True:
          nameURL=readURL()
          if not nameURL:
               print(colored("The text can't be left empty, try again","red"))
               continue
          if len(nameURL)<4:
               print(colored("The line is very short, try again","red"))
               continue
          return nameURL
def risk_percentage(score):
     risk=(score/18)*100
     if risk >100:
          risk=100
     if risk >= 40:
          return colored("High Risk (Phishing URL)","red"),risk
     elif risk >= 20:
          return colored("Medium Risk (Suspicious URL)","yellow"),risk
     else:
          return colored("Low Risk (Safe URL)","green"),risk

def checkUDRL():
     score=0
     flags=[]
     tlds = [".xyz", ".top", ".tk", ".ml", ".ga", ".cf", ".gq", ".site"]
     nameURL=areyousure() #"http://paypal.com@192.168.1.1:8080/login/verify"
     if not nameURL.startswith(("http://","https://")):
          URL_to_preas="http://"+nameURL
     else:
          URL_to_preas=nameURL
     parsed=urlparse(URL_to_preas)
     domain=parsed.netloc.split(":")[0]
     if if_domen_or_ip(domain.split("@")):
          score+=3
          flags.append("Using IP instead of domain")
     if "@" in nameURL:
          score+=3
          flags.append("The presence of a symbol (@) to hide the real address")
     if domain.replace("www.","").count(".")>4:
          score+=2
          flags.append(f"High number of sub-domains : {domain.replace("www.","").count(".")}")
     if len(nameURL) >75:
          score+=2
          flags.append(f"The link is long : {len(nameURL)}")
     if len(number_of_keywoeds(nameURL)) >1:
          score+=2
          flags.append(f"Spot suspicious keywords {number_of_keywoeds(nameURL)}")
     if parsed.port and parsed.port not in ["80","443"]:
          score+=2
          flags.append(f"Using a suspicious port : {parsed.port}")
     if "//" in nameURL[8:]:
          score+=2
          flags.append(f"The presence of a double internal conversion (//)")
     if any(domain.lower().endswith(tld) for tld in tlds):
          score+=2
          flags.append("It belongs to high-risk ranges")
     return score,flags
def print_res():
          # 1. استدعاء الدالة واستقبال القوائم في متغيرات
     score, flags = checkUDRL()
     status ,percentage = risk_percentage(score)
          # 2. طباعة التقرير بشكل منظم
     print("=" * 40)
     print(colored("(URL Analysis)","white"))
     print("=" * 40)
     print(f"The final result: {status}")
     print(f"Points of risk : {score}")
     print(f"Risk ratio: {percentage:.1f}%")

     print("\n🚨 Notes and Risks:")
     if flags:
          for flag in flags:
               print(colored(f"  • {flag}","red"))
     else:
          print("  • No dangerous indications were found .")
print("=" * 40)

nameoproject()
print_res()